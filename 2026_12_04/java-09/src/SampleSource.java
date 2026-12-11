// 介面：SampleSource（樣本來源）
// 意義：「能提供樣本數的東西」的共同約定；介面只規定要有哪些方法，不提供內容。
// 作用：讓探測車與樣本盒這兩種沒有繼承關係的類別，都能交給同一個報表方法。
// 契約：回傳非負樣本數；讀取不改變來源的任何狀態。
public interface SampleSource {
    int getSamples();
}
