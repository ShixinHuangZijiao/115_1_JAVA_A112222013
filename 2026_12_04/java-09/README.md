# java-09：抽象類別與介面

實際上課日 2026/12/04；AI 協助補作日 2026/12/11。來源：老師 week09 starter；實作與測試由 OpenAI Codex 協助，學生本人待辦見上一層 PERSONAL_REVIEW.md。

## 環境與內容

實際使用 Microsoft Build of OpenJDK 21.0.13.1（javac 21.0.13.1）。不用外部 Java 函式庫。

| 位置 | 內容 |
|---|---|
| src/ | 14 個正式 Java 檔：老師 12 檔加 SampleBatch、SampleBatchDemo |
| examples/ | 老師實際提供的 9 個範例檔；三個 main，與 src 分開編譯 |
| checks/ | Codex 撰寫的 RegressionCheck 與 Python 標準函式庫驗證器 |
| ../evidence/ | UTF-8 實測輸出、編譯診斷與錯誤副本證據；不含錯誤 Java 原稿 |

Rover 是共用狀態與流程的抽象父類別，StandardRover／HeavyRover 提供產量；SampleSource 是只讀樣本數的共同介面。SampleTray、SampleBatch 不繼承 Rover。報表只有一個 `print(String, SampleSource)`。

## PowerShell 編譯與執行

在本目錄執行。先確認 `java -version` 與 `javac -version`，編譯成功才執行：

```powershell
javac -encoding UTF-8 -d out src/*.java
if ($LASTEXITCODE -ne 0) { throw '編譯失敗，請先修正' }
java -cp out MissionLog
java -cp out CompareMissions
java -cp out HeavyRoverTry
java -cp out SampleReportDemo
java -cp out SampleBatchDemo
```

SampleReportDemo 預期：

```text
重型探測車 樣本數=6
樣本盒 樣本數=4
空盒 樣本數=0
```

SampleBatchDemo 預期（學生在 AI 引導後選擇 8、13）：

```text
混合樣本 樣本數=21
零樣本 樣本數=0
再次讀取 樣本數=21
```

CompareMissions：一般車 6/5/3、3 步；重型車 8/6/2、2 步、略過 1。HeavyRoverTry：15 行全部相符。

## 三個教學範例

```powershell
javac -encoding UTF-8 -d out-examples examples/*.java
if ($LASTEXITCODE -ne 0) { throw '範例編譯失敗' }
java -cp out-examples ParcelDemo
java -cp out-examples ScaleDemo
java -cp out-examples FixtureDemo
```

老師 README 寫 10 檔，目前實際倉庫是 9 個 Java 檔，三個入口皆已核對。原版說明保存在 examples/README_claude.md。

## 完整驗證

需 Python 3 與 JDK 在 PATH，無第三方 Python 套件：

```powershell
python -X utf8 checks/verify.py
```

驗證器會重新編譯，跑 37 項回歸斷言、老師 15 項檢查、三組範例、預期編譯錯誤、教師模擬 AI 前後及漏算／寫死反例。錯誤副本只在系統暫存目錄，證據寫到 ../evidence。

本人自選 9 份樣本盒的隔離驗證（正式 src 不變）：

```powershell
python -X utf8 checks/personal_case.py
```

正確版預期印 9；固定回傳 4 的錯誤副本印 4。證據存於 ../evidence/personal-case-nine.txt。

單獨跑 Java 回歸入口：

```powershell
javac -encoding UTF-8 -d out-checks src/*.java checks/RegressionCheck.java
if ($LASTEXITCODE -ne 0) { throw '測試編譯失敗' }
java -cp out-checks RegressionCheck
```

終端機中文顯示取決於終端機編碼；上述 Python 驗證器會明確以 UTF-8 接收 Java 管線輸出並存成 UTF-8 證據，避免把顯示亂碼誤認為程式邏輯錯誤。

## 完成狀態與提交

程式 TODO 1–4、課後 SampleBatch、工具測試及 AI 協助報告已完成。學生已在 AI 引導後完成草案、提問、採納理由與預測，並提供本人 IDEA SDK 及三支主要程式的執行截圖。本人已執行完整驗證器（37/37、15/15）及 9 份反例（正確 9／錯誤 4），並寫出觀察。F 本人責任作答已完成，同儕交換由本人確認，摘要標示 AI 整理；最後本人 GitHub 核對與保存尚待完成；不得將 Codex 操作寫成本人實測。

.gitignore 排除 out*/、*.class、bin、.idea、*.iml、experiments、ai-check 與 Python 暫存。學期 repo 沿用原本 .git，不在日期或專案內 git init。截止與繳交平台依老師公告。
