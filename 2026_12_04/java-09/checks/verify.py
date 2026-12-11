"""Python 標準函式庫驗證器。用法：在 java-09 執行 python -X utf8 checks/verify.py。

編譯錯誤與植入錯誤只在系統暫存副本，不改 src；證據寫入 ../evidence/。
"""
from pathlib import Path
import argparse
import json
import os
import re
import shutil
import subprocess
import tempfile

PROJECT = Path(__file__).resolve().parents[1]
EVIDENCE = PROJECT.parent / 'evidence'
EVIDENCE.mkdir(exist_ok=True)
parser = argparse.ArgumentParser()
parser.add_argument('--baseline', type=Path, help='可選：老師 week09/starter 目錄，驗證起始與完成版輸出一致')
args = parser.parse_args()
JAVA = shutil.which('java')
JAVAC = shutil.which('javac')
if not JAVA or not JAVAC:
    raise SystemExit('找不到 java/javac，請把 JDK bin 加入 PATH。')

def run(command, expected=0):
    # stdout/stderr 由 Python 接收；明確要求 Java 輸出 UTF-8，避免 CP950 被錯誤解碼。
    p = subprocess.run([str(x) for x in command], capture_output=True)
    stdout = p.stdout.decode('utf-8', errors='strict').replace('\r\n', '\n')
    stderr = p.stderr.decode('utf-8', errors='strict').replace('\r\n', '\n')
    if expected == 0 and p.returncode != 0:
        raise AssertionError(f'Command failed: {command}\n{stdout}{stderr}')
    if expected != 0 and p.returncode == 0:
        raise AssertionError(f'Expected failure: {command}')
    return stdout, stderr, p.returncode

def compile_sources(folder, output, extras=(), fail=False):
    return run([JAVAC, '-J-Dfile.encoding=UTF-8', '-J-Dstdout.encoding=UTF-8',
                '-J-Dstderr.encoding=UTF-8', '-encoding', 'UTF-8', '-d', output,
                *sorted(folder.glob('*.java')), *extras], expected=1 if fail else 0)

def java(output, main, fail=False):
    return run([JAVA, '-Dfile.encoding=UTF-8', '-Dstdout.encoding=UTF-8',
                '-Dstderr.encoding=UTF-8', '-cp', output, main], expected=1 if fail else 0)

def save(name, text):
    (EVIDENCE / name).write_text(text, encoding='utf-8')

expected_report = '重型探測車 樣本數=6\n樣本盒 樣本數=4\n空盒 樣本數=0\n'
expected_batch = '混合樣本 樣本數=21\n零樣本 樣本數=0\n再次讀取 樣本數=21\n'
summary = {'java': JAVA, 'javac': JAVAC, 'checks': []}

with tempfile.TemporaryDirectory(prefix='java-week09-') as scratch:
    temp = Path(scratch)
    output = temp / 'out'
    compile_sources(PROJECT / 'src', output, [PROJECT / 'checks' / 'RegressionCheck.java'])
    ver = run([JAVA, '-version'])[1] + run([JAVAC, '-version'])[0]
    save('environment.txt', ver + f'java={JAVA}\njavac={JAVAC}\n')
    outputs = {}
    for main in ('MissionLog', 'CompareMissions', 'HeavyRoverTry', 'SampleReportDemo', 'SampleBatchDemo', 'RegressionCheck'):
        stdout, stderr, _ = java(output, main)
        assert not stderr, (main, stderr)
        outputs[main] = stdout
        save(main + '.txt', stdout)
    assert outputs['SampleReportDemo'] == expected_report
    assert outputs['SampleBatchDemo'] == expected_batch
    assert '不符' not in outputs['HeavyRoverTry']
    assert outputs['HeavyRoverTry'].count('相符') == 15
    assert 'ALL PASSED: 37' in outputs['RegressionCheck']
    summary['checks'].append('正式六個入口；RegressionCheck 37/37、HeavyRoverTry 15/15')

    if args.baseline:
        baseline = args.baseline.resolve()
        baseout = temp / 'baseline-out'
        compile_sources(baseline, baseout)
        for main in ('MissionLog', 'CompareMissions', 'HeavyRoverTry'):
            before = java(baseout, main)[0]
            save('baseline-' + main + '.txt', before)
            assert before == outputs[main], main + ' changed baseline output'
        for name in ('Mission.java', 'MissionStep.java', 'MissionLog.java', 'CompareMissions.java', 'HeavyRover.java', 'HeavyRoverTry.java'):
            assert (baseline / name).read_bytes() == (PROJECT / 'src' / name).read_bytes(), name
        save('baseline-comparison.txt', 'MissionLog、CompareMissions、HeavyRoverTry：起始與完成版輸出逐字相同。\n六個沿用檔與老師 starter 位元組相同。\n')
        summary['checks'].append('三個基準入口輸出逐字相同；六個沿用檔位元組相同')

    example_out = temp / 'example-out'
    compile_sources(PROJECT / 'examples', example_out)
    for main, expected in {
        'ParcelDemo': '書籍 3公斤 運費=90元\n藥品 3公斤 運費=135元\n',
        'ScaleDemo': '行李箱 重量=13公斤\n貓 重量=5公斤\n咪咪：喵～\n同一隻貓用 Weighable 變數讀取：5公斤\n',
        'FixtureDemo': '測試資料重量=2\n測試資料重量=2\n',
    }.items():
        actual = java(example_out, main)[0]
        assert actual == expected, main
        save(main + '.txt', actual)
    summary['checks'].append('三個 examples 入口輸出符合預期')

    def variant(name, file, old, new):
        folder = temp / name
        shutil.copytree(PROJECT / 'src', folder)
        path = folder / file
        text = path.read_text(encoding='utf-8')
        assert text.count(old) == 1, (name, file)
        path.write_text(text.replace(old, new), encoding='utf-8')
        return folder

    # 預測在實驗前寫進此驗證器；屬 Codex 預測，不是學生事前作答。
    compile_cases = [
        ('abstract-new', 'CompareMissions.java', 'new StandardRover(20, 0)', 'new Rover(20, 0)', 'Rover is abstract; cannot be instantiated'),
        ('missing-yield', 'StandardRover.java', '    @Override\n    protected int exploreYield() {\n        return 2;\n    }', '', 'does not override abstract method exploreYield()'),
        ('tray-public', 'SampleTray.java', 'public int getSamples()', 'int getSamples()', 'attempting to assign weaker access privileges'),
    ]
    for name, file, old, new, diagnostic in compile_cases:
        folder = variant(name, file, old, new)
        stdout, stderr, code = compile_sources(folder, temp / (name + '-out'), fail=True)
        assert diagnostic in stderr, stderr
        save(name + '.txt', f'預測（Codex）：編譯失敗，含 {diagnostic}\nexit={code}\n' + stdout + stderr)
        summary['checks'].append(name + '：預期編譯失敗，診斷相符')

    for name, file, old, new, diagnostic in (
        ('example-abstract', 'ParcelDemo.java', '// Parcel unknown =', 'Parcel unknown =', 'Parcel is abstract; cannot be instantiated'),
        ('example-interface-method', 'ScaleDemo.java', '// System.out.println(item.meow());', 'System.out.println(item.meow());', 'cannot find symbol'),
        ('example-without-implements', 'ScaleDemo.java', '// weigh("包裹",', 'weigh("包裹",', 'cannot be converted to Weighable'),
    ):
        folder = temp / name
        shutil.copytree(PROJECT / 'examples', folder)
        path = folder / file
        text = path.read_text(encoding='utf-8')
        assert text.count(old) == 1
        path.write_text(text.replace(old, new), encoding='utf-8')
        stdout, stderr, code = compile_sources(folder, temp / (name + '-out'), fail=True)
        assert diagnostic in stderr, stderr
        save(name + '.txt', f'預測（Codex）：編譯失敗，含 {diagnostic}\nexit={code}\n' + stdout + stderr)
        summary['checks'].append(name + '：預期編譯失敗，診斷相符')

    # 教師模擬 AI：只把參數改成 Rover；保留原來三個呼叫，不能刪盒子來讓編譯通過。
    ai = variant('ai-check', 'SampleReport.java', 'String label, SampleSource source', 'String label, Rover source')
    stdout, stderr, code = compile_sources(ai, temp / 'ai-out', fail=True)
    assert stderr.count('SampleTray cannot be converted to Rover') == 2, stderr
    save('ai-before.txt', '預測（Codex）：車可通過型別檢查，樣本盒與空盒兩處失敗。\n' + f'exit={code}\n' + stderr)
    shutil.copyfile(PROJECT / 'src' / 'SampleReport.java', ai / 'SampleReport.java')
    compile_sources(ai, temp / 'ai-fixed-out')
    fixed = java(temp / 'ai-fixed-out', 'SampleReportDemo')[0]
    assert fixed == expected_report
    save('ai-after.txt', '最小修正：參數 Rover 改回 SampleSource；原三個呼叫不變。\n' + fixed)
    summary['checks'].append('教師模擬 AI：兩個盒子型別錯誤；最小修正後同三案例通過')

    # 真實 AI 建議：保留 print(String, SampleSource)，不增加車種分支；副本驗證相同三案例。
    actual_ai = temp / 'actual-ai-check'
    shutil.copytree(PROJECT / 'src', actual_ai)
    compile_sources(actual_ai, temp / 'actual-ai-out')
    actual = java(temp / 'actual-ai-out', 'SampleReportDemo')[0]
    assert actual == expected_report
    save('actual-ai-review.txt', 'Codex 審查建議：保留現有介面簽名與每次只讀一次的實作；不增加多載、轉型或車種判斷。\n副本重編譯、原三案例實際輸出：\n' + actual)
    summary['checks'].append('真實 Codex 建議：保留介面參數；副本三案例通過')

    mutations = [
        ('omit-first', 'SampleBatch.java', 'return firstCount + secondCount;', 'return secondCount;', '混合樣本 樣本數=13\n零樣本 樣本數=0\n再次讀取 樣本數=13\n'),
        ('omit-second', 'SampleBatch.java', 'return firstCount + secondCount;', 'return firstCount;', '混合樣本 樣本數=8\n零樣本 樣本數=0\n再次讀取 樣本數=8\n'),
        ('hardcoded-tray', 'SampleTray.java', 'return samples;', 'return 4;', None),
    ]
    for name, file, old, new, expected in mutations:
        folder = variant(name, file, old, new)
        mutantout = temp / (name + '-out')
        compile_sources(folder, mutantout, [PROJECT / 'checks' / 'RegressionCheck.java'])
        observed = java(mutantout, 'SampleBatchDemo' if expected else 'SampleReportDemo')[0]
        if expected:
            assert observed == expected
        else:
            assert observed == '重型探測車 樣本數=6\n樣本盒 樣本數=4\n空盒 樣本數=4\n'
        stdout, stderr, code = java(mutantout, 'RegressionCheck', fail=True)
        assert 'AssertionError' in stderr
        # 對寫死 4 的版本額外直接觀察新盒 11，不能只靠空盒抓錯。
        extra = ''
        if name == 'hardcoded-tray':
            (folder / 'CounterexampleDemo.java').write_text('public class CounterexampleDemo { public static void main(String[] args) { SampleReport.print("自選盒", new SampleTray(11)); } }', encoding='utf-8')
            compile_sources(folder, mutantout)
            extra = java(mutantout, 'CounterexampleDemo')[0]
            assert extra == '自選盒 樣本數=4\n'
        save(name + '.txt', '錯誤副本實際輸出：\n' + observed + extra + f'\n驗證器 exit={code}（正確攔截）\n' + stdout + stderr)
        summary['checks'].append(name + '：錯誤能編譯，但被實際案例與斷言抓到')

    assert len(list((PROJECT / 'src').glob('*.java'))) == 14
    # 教材說明寫 10 檔；目前倉庫實際提供 9 檔，三個入口都已執行驗證。
    assert len(list((PROJECT / 'examples').glob('*.java'))) == 9
    summary['status'] = 'PASS'
    summary['regression_assertions'] = 37
    summary['heavy_rover_checks'] = 15
    save('verification-summary.json', json.dumps(summary, ensure_ascii=False, indent=2) + '\n')
    print(json.dumps(summary, ensure_ascii=False, indent=2))
