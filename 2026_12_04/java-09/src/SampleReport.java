// 類別：SampleReport（樣本報表）
// 意義：地面站的共用報表工具。
// 作用：用一個 static 方法印出任何樣本來源的樣本數，每次一行。
public class SampleReport {
    // 報表只需要讀樣本數，不需要來源具有探測車行為。
    public static void print(String label, SampleSource source) {
        System.out.println(label + " 樣本數=" + source.getSamples());
    }
}
