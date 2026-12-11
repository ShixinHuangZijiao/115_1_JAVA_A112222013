# 本人學習與操作紀錄

程式與工具測試由 Codex 協助完成。以下第 1、2 節記錄學生在 AI 解說、逐題引導後於本次聊天提供的答案，不倒填為原程式完成前的獨立草案。本人已在 IDEA 確認 SDK 並執行三支主要程式；完整驗證器與 9 份反例也已由本人執行並提供成功截圖，結果與預測一致。

## 1. 設計草案、實際提問與採納理由（已完成）

以下保留學生的作答內容，省略每次結尾的確認問句。

- 報表需要的資料：「報表需要知道探測車和樣本盒各自有多少樣本。」
- 不改狀態的限制：「不應該，因為報表只是讀取和顯示數量，不應該改變原本的能源或樣本數。」
- 資料保存責任：「應該由探測車和樣本盒各自保存自己的樣本數，報表只負責讀取和顯示。」

### 學生實際送出的四句 AI 審查提問

> 我想讓同一份報表處理探測車和樣本盒，讀取它們各自保存的樣本數。報表只負責讀取和顯示，不能改變能源或樣本數。預期印出重型車6、樣本盒4、空盒0。請幫我檢查這個設計是否符合需求。

Codex 實際審查：設計符合需求；共同操作用 int getSamples()，報表參數用 SampleSource，讓車與樣本盒都可傳入；若只接受 Rover，樣本盒無法傳入。

### 學生採納理由

> 我採納這個建議，因為透過共同介面，報表就能讀取探測車和樣本盒各自的樣本數，而且不會改變它們原本的狀態。

Codex 隨後補充：介面讓不同來源可傳入；「讀取不改狀態」是實作必須遵守的約定，介面本身不會自動保證。本人的採納理由保留原文，並保留此技術釐清。

- [x] AI 解說後，學生逐題寫出草案。
- [x] 學生送出四句實際提問，取得 Codex 審查回覆。
- [x] 學生寫出採納理由；Codex 補充介面與無副作用的區別。

## 2. AI 引導後、本人親手重跑前的預測（預測與本人執行已完成）

- 參數只接受 Rover：「只有重型探測車能傳入，因為它是 Rover 的子類別；樣本盒和空樣本盒都不是探測車，所以不能傳入。」
- 批次與漏算：「正確合計是21份，漏算第一批會錯印13份，漏算第二批會錯印8份。」
- 抽象類別與具體子類別：「兩種情況都會編譯失敗，因為抽象類別不能直接建立物件，而具體子類別必須實作探索產量方法。」（兩種情況為直接 new Rover，以及 StandardRover 沒有實作探索產量。）
- 學生在引導後自選的新反例：「我選9份，預期會印出『自選盒 樣本數=9』。」目的是抓出固定回傳 4 的錯誤；現已由本人執行，正確版為 9、錯誤版為 4。

## 3. 親自在一套 IDE 操作並留下結果

1. IntelliJ IDEA → Open，開啟 `2026_12_04/java-09`；SDK 選安裝的 JDK 21。
2. 把 src 設為 Sources Root。examples 獨立編譯；不用把 experiments 或 ai-check 放進專案。
3. 先跑 CompareMissions，再跑 SampleReportDemo、SampleBatchDemo。不要以舊 class 代替重新編譯。
4. 在 java-09 的 PowerShell 跑 `python -X utf8 checks/verify.py`（需 Python 與 JDK 在 PATH）。
5. 用本人的新反例在 repo 外副本操作，先記預期，再執行；把一行輸出、差異、修正（若有）寫下。

- [x] 本人已開啟日期專案、確認 SDK 並從 IDEA 執行正式 src 的三支程式。
- [x] 本人輸出：重型車 6／樣本盒 4／空盒 0；批次 21／零樣本 0／重讀 21。
- [x] 本人跑完整驗證器：37/37、15/15，status=PASS，截圖已保存。
- [x] 本人執行 9 份新案例，正確版 9、錯誤版 4，並寫出預測與實測比較。
- 本人操作日期、JDK 與三支程式截圖：2026/12/11，Microsoft OpenJDK 21.0.13，見下方證據。
- 三支主要程式與新反例均符合預期；本人的實測觀察見下方，採納理由已記於第 1 節。

### 本人 IDEA 操作證據（2026/12/11）

學生提供 Project Structure 截圖，SDK 顯示 Microsoft OpenJDK 21.0.13；執行命令顯示 Microsoft JDK 21.0.13.102-hotspot 與 IntelliJ IDEA 2026.3.0.1。

實際開啟的是日期資料夾 `2026_12_04`。Modules 起初自動把 java-09/checks、examples、src 都標為 Sources；學生依引導取消 checks、examples 的來源標記、保留 src，並回覆完成。來源設定完成僅據學生回覆，未另提供完成後的 Modules 截圖。

| 本人執行入口 | 截圖中實際結果 | 核對 |
|---|---|---|
| CompareMissions | 一般車 6/5/3、3 步；重型車 8/6/2、2 步、略過 1 | 與基準一致，exit code 0 |
| SampleReportDemo | 重型探測車 6、樣本盒 4、空盒 0 | 與預測一致，exit code 0 |
| SampleBatchDemo | 混合樣本 21、零樣本 0、再次讀取 21 | 與預測一致，exit code 0 |

學生首次回傳批次驗證時，畫面仍是 SampleReportDemo（6、4、0）；經提醒改跑 SampleBatchDemo 後，才提供 21、0、21 的正確分頁截圖。不把第一次截圖當成批次測試成功，也沒有因此修改程式。

![本人確認 IDEA SDK](images/idea_sdk.png)

![本人執行 CompareMissions](images/idea_compare_missions.png)

![本人執行 SampleReportDemo](images/idea_sample_report_demo.png)

![本人執行 SampleBatchDemo](images/idea_sample_batch_demo.png)

### 本人完整驗證與 9 份反例（2026/12/11）

學生在 IDEA Terminal、java-09 目錄親自執行 `python -X utf8 checks/verify.py`，截圖顯示 status=PASS、regression_assertions=37、heavy_rover_checks=15；預期編譯失敗及錯誤副本攔截皆符合預期。

再由學生親自執行 `python -X utf8 checks/personal_case.py`。此入口由 Codex 依學生已選的 9 份案例準備；學生本人執行前已寫下預期 9。正確副本實際印 9，固定回傳 4 的錯誤副本實際印 4，顯示 PASS，正式 src 未修改。錯誤副本位於系統暫存目錄、自動清除。

本人實測觀察（省略確認問句）：

> 實際結果與我的預測相同，正確版印出9份，錯誤版卻印出4份，因為9和4不同，所以能抓出固定回傳4的錯誤。

![本人執行完整驗證](images/idea_full_verification.png)

![本人執行 9 份反例](images/idea_personal_case_nine.png)

原始輸出見 [personal-case-nine.txt](evidence/personal-case-nine.txt)；本人完整驗證摘要見 [personal-verification-summary.json](evidence/personal-verification-summary.json)。

### 本人對抽象類別與介面的說明

以下由學生在 AI 逐題引導後作答，不標示為未經提示的獨立初版：

> SampleBatch 應該只實作 SampleSource 介面，因為它只需要提供樣本數，沒有能源或探索行動，不是一種探測車。

> Rover 適合設計成抽象類別，因為一般車和重型車可以共用能源、樣本數與行動流程，但探索產量不同，所以要求子類別各自實作探索產量方法。



### 本人 F 段責任對照作答

開啟 Mission.java、核對 private Rover rover 後，學生於聊天作答（省略確認問句）：

> 因為 Mission 需要讓探測車執行指令和判斷停止狀態，所以要使用 Rover；SampleSource 只能提供樣本數，沒有執行指令的功能。

關於實作介面的 public，學生作答：

> 會編譯失敗，因為介面中的 getSamples() 是 public，實作時不能縮小存取範圍，所以不能漏寫 public。

### 同儕交換狀態與重點摘要

學生在本次聊天確認「有」與同學交換答案；同學姓名、日期與具體對話未提供。以下是 Codex 根據課程要求與學生現有作答整理的學習重點，**不是同學發言或當時對話的逐字紀錄**：

1. Mission 需要執行指令、判斷停止狀態，欄位使用 Rover；報表只讀取數量，參數使用 SampleSource。
2. SampleTray 不是探測車，透過 implements SampleSource 接入報表；不能只因要讀數量就讓它繼承 Rover。
3. 介面 getSamples 是 public，實作不能縮小存取範圍，漏寫 public 會編譯失敗。

交換答案的發生據學生本人確認記錄；摘要由 AI 協助整理，不另補寫未提供的參與者或對話細節。



## 4. 確認與繳交

- [x] 我已在引導後說明 Rover 為何抽象、SampleBatch 為何只實作介面。
- [x] 已在引導後回答 F 段責任對照；本人於聊天確認有與同學交換答案。具體對話未提供，摘要由 AI 整理並標示來源。
- [x] 我已補本人草案、提問、回覆、採納理由、本人實測及結果比較。
- [ ] 我已在 GitHub Desktop 選對 repo/main，核對這次日期的程式與報告。
- [ ] 補寫後再次 commit、push，確認 GitHub 最新檔案。
- [ ] 向老師確認繳交平台與期限，繳交 repo 網址、`2026_12_04` 目錄及最終 commit。

AI 已完成的 Git 操作與 clone 結果見 GIT_VERIFICATION.md；這些是 Codex 的工具操作，不替代本人檢查。
