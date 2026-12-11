// 類別：StandardRover（一般探測車）
// 意義：一種具體的探測車（extends Rover），探索一次得 2 份樣本。
// 作用：Rover 改成抽象類別後，用來建立「一般車」的物件；建構資料仍交給父類別 Rover 保存。
public class StandardRover extends Rover {
    // 建構子：能源與樣本交給父類別 Rover 保存。
    public StandardRover(int energy, int samples) {
        super(energy, samples);
    }

    // 一般車只提供產量；扣能源、加樣本與計次沿用父類別流程。
    @Override
    protected int exploreYield() {
        return 2;
    }
}
