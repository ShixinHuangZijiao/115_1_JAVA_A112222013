"""學生案例：9 份樣本盒。所有編譯與錯誤修改只在系統暫存副本。

在 java-09 執行 python -X utf8 checks/personal_case.py。
執行前預測已由學生在聊天寫下：自選盒 樣本數=9。
"""
from pathlib import Path
import shutil
import subprocess
import tempfile

project = Path(__file__).resolve().parents[1]
java = shutil.which('java')
javac = shutil.which('javac')
if not java or not javac:
    raise SystemExit('找不到 java/javac，請確認 JDK bin 在 PATH。')

def run(command):
    result = subprocess.run([str(item) for item in command], capture_output=True)
    stdout = result.stdout.decode('utf-8').replace('\r\n', '\n')
    stderr = result.stderr.decode('utf-8').replace('\r\n', '\n')
    if result.returncode:
        raise RuntimeError(stdout + stderr)
    return stdout

def check(folder, output):
    run([javac, '-J-Dfile.encoding=UTF-8', '-J-Dstdout.encoding=UTF-8',
         '-J-Dstderr.encoding=UTF-8', '-encoding', 'UTF-8', '-d', output,
         *sorted(folder.glob('*.java'))])
    return run([java, '-Dfile.encoding=UTF-8', '-Dstdout.encoding=UTF-8',
                '-Dstderr.encoding=UTF-8', '-cp', output, 'PersonalCaseDemo'])

with tempfile.TemporaryDirectory(prefix='java09-personal-nine-') as scratch:
    temp = Path(scratch)
    source = temp / 'src'
    shutil.copytree(project / 'src', source)
    (source / 'PersonalCaseDemo.java').write_text('''public class PersonalCaseDemo {
    public static void main(String[] args) {
        SampleReport.print("自選盒", new SampleTray(9));
    }
}
''', encoding='utf-8')
    correct = check(source, temp / 'out-correct')
    if correct != '自選盒 樣本數=9\n':
        raise AssertionError('正確版與學生預測不同：' + correct)

    tray = source / 'SampleTray.java'
    original = tray.read_text(encoding='utf-8')
    if original.count('return samples;') != 1:
        raise AssertionError('SampleTray 已變更，未修改副本；請先檢查方法內容。')
    tray.write_text(original.replace('return samples;', 'return 4;'), encoding='utf-8')
    incorrect = check(source, temp / 'out-incorrect')
    if incorrect != '自選盒 樣本數=4\n':
        raise AssertionError('錯誤副本不是預期的固定 4：' + incorrect)
    if correct == incorrect:
        raise AssertionError('此案例未能區分正確版與錯誤副本。')

    text = ('學生先前預測：自選盒 樣本數=9\n'
            + '\n正確版實際輸出：\n' + correct
            + '\n只在暫存副本把 getSamples 改成固定回傳 4：\n' + incorrect
            + '\nPASS：9 份案例可抓出寫死為 4 的錯誤；正式 src 未修改。\n')
    evidence = project.parent / 'evidence' / 'personal-case-nine.txt'
    evidence.parent.mkdir(exist_ok=True)
    evidence.write_text(text, encoding='utf-8')
    print(text, end='')
