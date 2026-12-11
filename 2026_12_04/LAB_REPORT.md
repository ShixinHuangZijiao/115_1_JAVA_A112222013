# 第九週實作報告：抽象類別與介面

姓名：曹臣緯　學號：A112222013
實際上課日期：2026/12/04（學生於本次對話確認）
補作與工具驗證日期：2026/12/11
實際 JDK：Microsoft Build of OpenJDK 21.0.13.1；javac 21.0.13.1

**來源與完成狀態**：程式修改、測試工具、本報告及下列解釋由 OpenAI Codex 協助完成。所有標為「工具實測」的結果確實由 Codex 在本機執行；不表示學生本人已親手執行。學生初次不理解設計問題，後續在 AI 解說、逐題引導下，已親自回答三項草案、四句審查提問、採納理由及親手重跑前預測，另自選 9 份樣本盒作新反例；沒有倒填為原程式完成前的獨立草案。本人已在 IDEA 確認 SDK 並執行三支主要程式。本人也已執行完整驗證器與 9 份新反例，並寫出實測觀察及抽象／介面責任說明。完整作答、截圖及F 本人作答、依本人確認記錄的同儕交換狀態見 [PERSONAL_REVIEW.md](PERSONAL_REVIEW.md)。

教材：[老師 week09](https://github.com/shuochenghu/115_1_Java_student/tree/main/week09)，核對版本 `8e5e423e1068d6ac36f83ab0190f85ddbe453ef2`。依 HTML 投影片 A–G、starter、examples、AI_USAGE_template 整理。倉庫未附投影片引用的 `student_lab.md`、`assignment.md`，因此本報告依現有題號建立。

## A｜第八週基準與呼叫追蹤

以下是 Codex 協助整理的解釋，待學生理解後確認：

1. `Rover rover = new HeavyRover(20, 0)` 的宣告型態是 Rover，實際物件是 HeavyRover。`execute(1)` 經 HeavyRover 的覆寫交回 `super.execute(1)`，父類別的 private explore 呼叫可覆寫的 exploreYield，由 HeavyRover 回傳 3。
2. 一般車探索兩次只有 4 份，所以還要讀第 3 個掃描指令；重型車兩次已得 6 份，停止讀取後續指令。
3. 從老師未修改 starter 編譯執行，再和完成版比對。MissionLog、CompareMissions、HeavyRoverTry 三個入口輸出逐字相同，證據見 [baseline-comparison.txt](evidence/baseline-comparison.txt)。

工具實測 CompareMissions 完整輸出：

```text
=== 一般探測車 ===
=== 任務回放 ===
步驟 1: 指令=1, 結果=成功, 能源=14
步驟 2: 指令=1, 結果=成功, 能源=8
步驟 3: 指令=2, 結果=成功, 能源=6
指令次數[0..3]=[0, 2, 1, 0]
步數=3, 成功=3, 拒絕=0, 略過=0
最低能源=6
最終能源=6, 樣本數=5, 行動次數=3 -> 任務成功
電量百分比=30.0
=== 重型探測車 ===
=== 任務回放 ===
步驟 1: 指令=1, 結果=成功, 能源=14
步驟 2: 指令=1, 結果=成功, 能源=8
指令次數[0..3]=[0, 2, 0, 0]
步數=2, 成功=2, 拒絕=0, 略過=1
最低能源=8
最終能源=8, 樣本數=6, 行動次數=2 -> 任務成功
電量百分比=40.0
```

JDK 與執行檔路徑見 [environment.txt](evidence/environment.txt)。老師起始報表入口僅印「尚未完成」，已由正式版本換成三個來源的呼叫。

## B｜抽象 Rover（TODO 1–2）

- TODO 1：StandardRover 沿用 `super(energy, samples)`；加 `@Override protected int exploreYield()`，固定回傳 2，不重複宣告 energy 或 samples。
- TODO 2：Rover 改為 abstract，產量改成 `protected abstract int exploreYield();`；共同的欄位、建構子、扣能源、探索、掃描、充電、計次與停止規則保持原樣。
- HeavyRover 的探索產量仍為 3，鑽探仍耗 8、得 3；Mission、MissionStep、MissionLog、CompareMissions、HeavyRover、HeavyRoverTry 均直接沿用老師 starter，驗證六檔位元組相同。

工具實測 HeavyRoverTry：**15/15 相符**，完整輸出見 [HeavyRoverTry.txt](evidence/HeavyRoverTry.txt)。一般車 6/5/3、重型車 8/6/2，步數分別為 3、2，與 A 段基準一致。

### B4｜在隔離副本做編譯實驗

下列原工具預測由 Codex 先寫於驗證腳本，再執行。學生後續在 AI 解說後、本人親手重跑前已答：「兩種情況都會編譯失敗，因為抽象類別不能直接建立物件，而具體子類別必須實作探索產量方法。」本人執行診斷尚待補，不倒填成已操作。

| 副本改動 | Codex 預測 | 工具實際診斷 | 原因 |
|---|---|---|---|
| `new StandardRover(20, 0)` 改為 `new Rover(20, 0)` | 編譯失敗 | `Rover is abstract; cannot be instantiated` | 抽象類別不能直接建立物件 |
| 刪除 StandardRover 產量覆寫（額外驗證） | 編譯失敗 | `does not override abstract method exploreYield() in Rover` | 具體子類別必須補齊抽象方法 |

錯誤診斷原文：[abstract-new.txt](evidence/abstract-new.txt)、[missing-yield.txt](evidence/missing-yield.txt)。錯誤原始碼只放系統暫存副本，正式 src 可編譯。

Mission 的欄位仍可宣告為 Rover：抽象類別可作為變數或參數型態，實際物件則由 StandardRover 或 HeavyRover 等具體子類別建立。

## C｜介面草案、來源與共用報表（TODO 3–4）

**草案來源**：以下為 AI 協助的設計說明，並非學生在詢問 AI 前自行寫出的草案。學生原始回覆為「我不太理解這些問題我要怎摸回答，這會影響到甚麼關係嗎」。學生現已在後續引導中完成本人草案、實際四句提問與採納理由，見 PERSONAL_REVIEW 與 AI_USAGE 的補作紀錄。

| 設計問題 | AI 協助說明 |
|---|---|
| 報表讀什麼？ | 從收到的來源讀目前樣本數，無須參數 |
| 共同方法 | `int getSamples();`，回傳非負數，讀取不改變狀態 |
| 誰提供方法？ | Rover 與 SampleTray；HeavyRover 透過 Rover 繼承該實作 |
| 資料由誰持有？ | 車、盒、批次各持有自己的資料；報表只負責格式化 |

TODO 3a：定義 SampleSource；3b：Rover 宣告 `implements SampleSource`，既有 public getSamples 加 @Override；3c：SampleTray 實作同一介面、回自己的 final 欄位。

TODO 4：只用 `public static void print(String label, SampleSource source)`，每次只呼叫一次 source.getSamples。SampleReportDemo 保留重型車、盒子、空盒三個案例。

工具實測：

```text
重型探測車 樣本數=6
樣本盒 樣本數=4
空盒 樣本數=0
```

同一行程式的 source 宣告型態都是 SampleSource：heavy 的實際物件是 HeavyRover，使用繼承自 Rover 的讀取方法；tray、empty 是兩個獨立 SampleTray，讀各自的欄位。重讀後車仍為 8/6/2，沒有能源、樣本或計次副作用。

### 自選反例（由 Codex 設計）

選擇 11 份的另一個樣本盒，預期 `自選盒 樣本數=11`。正確版實測 11；在副本把 SampleTray.getSamples 寫死 return 4，實際得到 `自選盒 樣本數=4`，空盒也錯印 4；RegressionCheck 以 AssertionError 拒絕該錯誤版本。見 [hardcoded-tray.txt](evidence/hardcoded-tray.txt)。此 11 份工具測試不能冒稱為學生獨立提出的反例。學生後續在引導後自選 9 份，預期「自選盒 樣本數=9」；本人現已操作，正確版印 9、固定 4 副本印 4，PASS。學生說明：「實際結果與我的預測相同，正確版印出9份，錯誤版卻印出4份，因為9和4不同，所以能抓出固定回傳4的錯誤。」見 evidence/personal-case-nine.txt 與 PERSONAL_REVIEW 截圖。

## D｜三組教學範例與巢狀／匿名類別

examples 與 src 分開編譯。教材說明寫 10 個 Java 檔，目前遠端實際提供 **9 個**，三個入口皆可執行。沒有補造缺失檔案。

| 入口 | Codex 執行前預期 | 工具實際 |
|---|---|---|
| ParcelDemo | 書籍 90 元、藥品 135 元 | 與預期相同；見 [ParcelDemo.txt](evidence/ParcelDemo.txt) |
| ScaleDemo | 行李箱 13 公斤、貓 5 公斤、叫聲、介面參考讀到 5 | 與預期相同；見 [ScaleDemo.txt](evidence/ScaleDemo.txt) |
| FixtureDemo | 兩行都是「測試資料重量=2」 | 與預期相同；見 [FixtureDemo.txt](evidence/FixtureDemo.txt) |

FixedWeight 的 getWeight 在具名 private static 巢狀類別裡；另一個 getWeight 在 `new Weighable() { ... }` 的匿名類別裡。兩個物件都實作 Weighable，因此可交給 `show(Weighable)`。static 巢狀類別不需要先建立外層物件；一般非 static 內部類別需要，本週僅要求看懂。

examples 三項副本編譯實驗也已實測：直接 new Parcel → 抽象類別無法建立；`item.meow()` → 介面宣告型態沒有該方法；把未宣告 implements 的 NormalParcel 傳入秤 → 不能轉成 Weighable。原始診斷見 evidence 下 `example-*.txt`。

## E｜AI 審查與同案例重測

完整來源揭露與紀錄見 [AI_USAGE.md](AI_USAGE.md)。

1. **教師模擬**：SampleReport 參數錯用 Rover；Codex 預測車可傳入、兩個盒子不可傳入。保留全部三個呼叫，在隔離副本編譯，得到兩處 `SampleTray cannot be converted to Rover`。只將報表參數改回 SampleSource，再以原三個案例重測，輸出 6、4、0。見 [ai-before.txt](evidence/ai-before.txt)、[ai-after.txt](evidence/ai-after.txt)。
2. **真實 AI**：學生實際請 Codex 依規範完成第九週程式、測試、報告；Codex 採用介面參數，不新增車種分支、多載或強制轉型。完成碼另複製到獨立副本、重新編譯並跑原三個案例；輸出仍是 6、4、0。見 [actual-ai-review.txt](evidence/actual-ai-review.txt)。
3. **後續本人學習補作**：學生已在 AI 引導後回答草案、送出四句審查提問，收到 Codex 建議，再寫出採納理由；完整問答見 AI_USAGE 與 PERSONAL_REVIEW。不倒填為原程式完成前的人工初版。本人已在 IDEA 成功執行 CompareMissions、SampleReportDemo、SampleBatchDemo，截圖見 PERSONAL_REVIEW；本人也已在 Terminal 執行完整驗證器（含預期編譯錯誤）與 9 份新反例，兩項皆 PASS，原始輸出與截圖見 PERSONAL_REVIEW。

## F｜看圖核對責任

學生已在引導後回答 Mission 的欄位責任與介面方法可見性，並於聊天確認有與同學交換答案。以下概念由 Codex 協助整理；本人原答及摘要的來源區分見 PERSONAL_REVIEW。

- `Mission` 的 `private Rover rover` 需要整套行動與停止能力，所以用 Rover；`SampleReport.print` 的參數只需要讀樣本數，所以用 SampleSource。
- SampleTray 沒有能源與行動，不是探測車；它到 SampleSource 的箭頭代表實作介面，而非繼承 Rover。
- StandardRover、HeavyRover 到 Rover 是實線空心三角（繼承）；Rover、SampleTray 到 SampleSource 是虛線空心三角（實作）；報表使用介面是相依。
- 在副本拿掉 SampleTray.getSamples 的 public，實際診斷 `attempting to assign weaker access privileges; was public`。見 [tray-public.txt](evidence/tray-public.txt)。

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

本週要求讀圖核對，沒有另列自行繪製 UML 為必繳，故不把前週的繪圖要求套入本週。

## 課後必做｜SampleBatch

新增 SampleBatch 與 SampleBatchDemo；兩批數量以 private final 欄位保存，建構契約每批 0..100；回傳合計，不自動夾值，也不增加規格未要求的輸入介面。讀取沒有狀態改變。

學生在 AI 提供選項後選擇 **8、13**，合計 **21**；該合計由 AI 引導時提供，不當作學生獨立的事前計算。後續學生已回答本人下一次執行前的預測：「正確合計是21份，漏算第一批會錯印13份，漏算第二批會錯印8份。」

```text
混合樣本 樣本數=21
零樣本 樣本數=0
再次讀取 樣本數=21
```

| 案例 | 預期 | 工具實際 |
|---|---|---|
| 8、13 | 21 | 21 |
| 漏算第一批的副本 | 錯印 13 | 錯印 13，斷言攔截 |
| 漏算第二批的副本 | 錯印 8 | 錯印 8，斷言攔截 |
| 0、0 | 0 | 0 |
| 同一個 8、13 物件重讀 | 21，且狀態不變 | 21 |
| 0、13／8、0 | 13／8 | 13／8 |
| 100、100 | 200 | 200 |
| 另一個 3、10 物件 | 13，原物件仍 21 | 13；原物件仍 21 |

漏算副本證據：[omit-first.txt](evidence/omit-first.txt)、[omit-second.txt](evidence/omit-second.txt)。

責任差別：Rover 有共同能源、樣本狀態與行動流程，適合用抽象類別共用實作，並強迫具體車種交代探索產量。SampleBatch 只保存兩批數量、提供合計，沒有探測車行為；它實作 SampleSource 就能沿用同一個 SampleReport.print。新增批次來源不需要修改報表方法，原本的車與樣本盒結果也不變。

學生本人在引導後的責任說明：

> SampleBatch 應該只實作 SampleSource 介面，因為它只需要提供樣本數，沒有能源或探索行動，不是一種探測車。

> Rover 適合設計成抽象類別，因為一般車和重型車可以共用能源、樣本數與行動流程，但探索產量不同，所以要求子類別各自實作探索產量方法。

匿名固定來源擴充為課後選做，未另外實作選做 Demo；RegressionCheck 中的匿名來源僅用來測試報表確實只讀一次，不冒稱學生已做選做。

## 測試總表與重跑方式

- 正式 src 共 14 個 Java 檔，老師 starter 12 檔加 SampleBatch、SampleBatchDemo。
- RegressionCheck：37/37；HeavyRoverTry：15/15。
- 正式五個 main、額外 RegressionCheck，以及三個 examples 入口均已實際執行。
- 六項預期編譯失敗實驗（主線三項、examples 三項）、教師模擬修正前後、真實 Codex 建議副本、三種可編譯錯誤副本均已驗證。
- 錯誤副本在系統暫存資料夾中建立並自動清除，不放進正式 src，不提交 experiments 或 ai-check。

完整摘要：[verification-summary.json](evidence/verification-summary.json)；37 項結果：[RegressionCheck.txt](evidence/RegressionCheck.txt)。

在 java-09 執行 `python -X utf8 checks/verify.py` 可重跑，不需第三方套件。Python 與 JDK 必須可在 PATH 找到；驗證器會讓 Java 在管線中使用 UTF-8，證據檔統一 UTF-8。

## G｜保存及取回

- [x] Codex 本機完成正式版重新編譯與工具測試。
- [x] 專案 .gitignore 排除編譯產物、IDE 暫存、experiments、ai-check。
- [x] Codex 已推送程式提交 f26cd93，並從 GitHub 全新 clone 後重跑完整驗證，37/37、15/15 通過。
- [x] 學生已於 AI 引導後完成草案、四句實際提問、採納理由及本人重跑前預測，詳見 PERSONAL_REVIEW。
- [x] 學生已提供 SDK 與三支主要程式的 IDEA 執行截圖；輸出相符、exit code 0。
- [x] 本人已執行完整驗證器、9 份新反例，並回答實測觀察與抽象／介面責任說明。
- [x] 已記錄 F 本人責任作答與同儕交換狀態（交換由本人確認；摘要為 AI 協助整理）。
- [ ] 本人 GitHub 核對與最後保存待完成。
- Git 提交、推送與新 clone 驗證狀態：見 [GIT_VERIFICATION.md](GIT_VERIFICATION.md)。

繳交平台與期限由教師另行公告，本教材未提供，尚待學生確認。F 兩人交換答案依本人在聊天回覆「有」記錄；具體對話未提供，不生成虛構發言。
