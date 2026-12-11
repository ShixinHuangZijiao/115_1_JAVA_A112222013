// 課後作業入口：沿用同一個 SampleReport.print，驗證合計、零樣本與重讀。
// 學生在本次對話中選擇 8、13，預期合計 21；不是教師示範的 2、5。
public class SampleBatchDemo {
    public static void main(String[] args) {
        SampleBatch batch = new SampleBatch(8, 13);
        SampleReport.print("混合樣本", batch);
        SampleReport.print("零樣本", new SampleBatch(0, 0));
        SampleReport.print("再次讀取", batch);
    }
}
