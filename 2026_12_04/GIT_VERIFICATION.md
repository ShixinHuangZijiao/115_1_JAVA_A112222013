# Git 保存與取回驗證

來源專案：`ShixinHuangZijiao/115_1_JAVA_A112222013`，分支 main。開始時本機與 origin/main 同為 `c0ba3577b8581eed0e578682256e7d9f64ad1c62`，工作目錄乾淨。

本次只新增 `2026_12_04`，日期由學生確認。

## Codex 實際操作結果（2026/12/11）

- 原專案：`C:\Users\qkall\OneDrive\文件\GitHub\115_1_JAVA_A112222013`。
- 程式與測試提交：`f26cd9337587c92cd48d545a11a8df7a6a748a10`。
- 推送：成功，Git 回覆 `c0ba357..f26cd93 main -> main`。
- 以 `git ls-remote` 確認 origin/main 同為上述提交；不是只看到本機 Changes 空白就宣稱成功。
- 原 repo 以外的全新遠端 clone：`C:\Users\qkall\Documents\Codex\2026-12-11\new-chat\work\week09-remote-check`。以 GitHub HTTPS clone，沒有從原本地資料夾複製，原副本未刪除。
- 新 clone 的 HEAD：`f26cd9337587c92cd48d545a11a8df7a6a748a10`。
- 新 clone 內執行 `python -X utf8 2026_12_04/java-09/checks/verify.py`：PASS，RegressionCheck 37/37、HeavyRoverTry 15/15；三個 examples、六項預期編譯失敗、AI 前後及三種錯誤副本亦通過。
- 這一份紀錄補上後另做文件提交並推送；該文件提交不改已驗證的 Java 與測試程式。

新 clone 的 SampleReportDemo 實際三行：

```text
重型探測車 樣本數=6
樣本盒 樣本數=4
空盒 樣本數=0
```

新 clone 的 SampleBatchDemo 實際三行：

```text
混合樣本 樣本數=21
零樣本 樣本數=0
再次讀取 樣本數=21
```

取回驗證摘要另存 [clone-verification-summary.json](evidence/clone-verification-summary.json)。

## 登入與本人操作狀態

第一次推送一度等待 GitHub Credential Manager。Codex 因等待登入請學生在 Desktop 推送；隨後原推送程序已成功完成，之後學生回覆「出現錯誤／找不到按鈕」。沒有把這個回覆寫成學生親自 Push 成功，也不需要學生重複推送已保存的提交。

GitHub 網頁擷取工具無法開啟該頁，因此遠端保存已由 Git 推送結果、ls-remote 及從 GitHub 全新 clone 證實；**人工網頁目視核對仍待學生完成**。可開啟 [第九週目錄](https://github.com/ShixinHuangZijiao/115_1_JAVA_A112222013/tree/main/2026_12_04) 檢查 src、LAB_REPORT、AI_USAGE。

前述推送與全新 clone 驗證由 Codex 執行；之後學生已親自確認 SDK、執行三個入口、完整驗證器與 9 份案例，並完成草案及責任作答，證據見 PERSONAL_REVIEW。F 同儕交換由學生在聊天確認，學習摘要由 AI 整理，未補寫虛構對話。

## 後續本人學習紀錄的保存狀態

上述本人答案、IDE 截圖、完整驗證及 9 份案例已補進本機檔案；最後一次已確認遠端的提交仍為 697a733。新補的學習紀錄尚待 GitHub Desktop 檢查、commit、push 與遠端核對，不能把先前程式的推送成功當成這些新紀錄也已上傳。
