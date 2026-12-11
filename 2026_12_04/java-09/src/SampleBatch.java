// 兩批樣本的固定來源；建構契約：每批為 0..100 的整數。
// 只實作報表需要的讀取能力，不具有探測車的能源與行動。
public class SampleBatch implements SampleSource {
    private final int firstCount;
    private final int secondCount;

    public SampleBatch(int firstCount, int secondCount) {
        this.firstCount = firstCount;
        this.secondCount = secondCount;
    }

    // 每次以兩個欄位計算合計，不改動來源。
    @Override
    public int getSamples() {
        return firstCount + secondCount;
    }
}
