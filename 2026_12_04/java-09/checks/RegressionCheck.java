import java.io.ByteArrayOutputStream;
import java.io.PrintStream;
import java.nio.charset.StandardCharsets;
import java.util.Arrays;

// 額外驗證入口，由 Codex 撰寫；與 src 一起編譯，獨立執行。
// 失敗會拋出 AssertionError 並以非零狀態結束，不只印「不符」。
public class RegressionCheck {
    private static int passed;

    private static void equal(String name, Object actual, Object expected) {
        if (!expected.equals(actual)) {
            throw new AssertionError(name + ": expected=" + expected + ", actual=" + actual);
        }
        passed++;
        System.out.println("PASS " + name + ": " + actual);
    }

    private static String state(Rover rover) {
        return rover.getEnergy() + "/" + rover.getSamples() + "/" + rover.getActionCount();
    }

    private static String report(String label, SampleSource source) {
        PrintStream previous = System.out;
        ByteArrayOutputStream bytes = new ByteArrayOutputStream();
        try (PrintStream capture = new PrintStream(bytes, true, StandardCharsets.UTF_8)) {
            System.setOut(capture);
            SampleReport.print(label, source);
        } finally {
            System.setOut(previous);
        }
        return bytes.toString(StandardCharsets.UTF_8).replace("\r\n", "\n");
    }

    public static void main(String[] args) {
        Rover normal = new StandardRover(20, 0);
        Mission normalMission = new Mission(normal);
        normalMission.run(new int[] {1, 1, 2});
        equal("normal-final", state(normal), "6/5/3");
        equal("normal-steps", normalMission.getStepCount(), 3);
        equal("normal-outcome", normalMission.getOutcome(), "任務成功");
        equal("normal-counts", Arrays.toString(normalMission.countCommands()), "[0, 2, 1, 0]");

        Rover heavy = new HeavyRover(20, 0);
        Mission heavyMission = new Mission(heavy);
        heavyMission.run(new int[] {1, 1, 2});
        equal("heavy-final", state(heavy), "8/6/2");
        equal("heavy-steps", heavyMission.getStepCount(), 2);
        equal("heavy-outcome", heavyMission.getOutcome(), "任務成功");
        equal("heavy-counts", Arrays.toString(heavyMission.countCommands()), "[0, 2, 0, 0]");

        equal("report-heavy", report("重型探測車", heavy), "重型探測車 樣本數=6\n");
        equal("report-tray", report("樣本盒", new SampleTray(4)), "樣本盒 樣本數=4\n");
        equal("report-empty", report("空盒", new SampleTray(0)), "空盒 樣本數=0\n");
        equal("report-counterexample", report("自選盒", new SampleTray(11)), "自選盒 樣本數=11\n");
        report("重讀", heavy);
        equal("report-does-not-change-rover", state(heavy), "8/6/2");

        int[] readCount = {0};
        SampleSource once = new SampleSource() {
            @Override
            public int getSamples() {
                readCount[0]++;
                return 9;
            }
        };
        equal("report-interface-source", report("計次來源", once), "計次來源 樣本數=9\n");
        equal("report-reads-once", readCount[0], 1);

        SampleBatch batch = new SampleBatch(8, 13);
        equal("batch-sum", batch.getSamples(), 21);
        equal("batch-report", report("混合樣本", batch), "混合樣本 樣本數=21\n");
        equal("batch-reread", batch.getSamples(), 21);
        equal("batch-zero", new SampleBatch(0, 0).getSamples(), 0);
        equal("batch-first-zero", new SampleBatch(0, 13).getSamples(), 13);
        equal("batch-second-zero", new SampleBatch(8, 0).getSamples(), 8);
        equal("batch-upper-bound", new SampleBatch(100, 100).getSamples(), 200);
        equal("batch-independent-instance", new SampleBatch(3, 10).getSamples(), 13);
        equal("batch-original-still-same", batch.getSamples(), 21);

        Rover low = new StandardRover(5, 0);
        equal("low-explore-rejected", low.execute(1), "能源不足");
        equal("low-state-unchanged", state(low), "5/0/0");
        Rover exact = new StandardRover(6, 3);
        Mission exactMission = new Mission(exact);
        exactMission.run(new int[] {1, 3});
        equal("success-before-exhaustion", exactMission.getOutcome(), "任務成功");
        equal("exact-final", state(exact), "0/5/1");
        equal("stops-without-reading-next", exactMission.getStepCount(), 1);
        equal("cannot-charge-after-stop", exact.execute(3), "任務已停止");
        equal("stopped-state-unchanged", state(exact), "0/5/1");

        Rover drill = new HeavyRover(20, 0);
        Mission drillMission = new Mission(drill);
        drillMission.run(new int[] {4, 1, 2});
        equal("dispatch-command-four", state(drill), "6/6/2");
        equal("drill-count", ((HeavyRover) drill).getDrillCount(), 1);
        equal("drill-stops-at-two", drillMission.getStepCount(), 2);
        Rover invalid = new StandardRover(20, 0);
        equal("normal-command-four-invalid", invalid.execute(4), "無效指令");
        equal("invalid-state-unchanged", state(invalid), "20/0/0");
        equal("history-is-snapshot", normalMission.getStep(0).getEnergy(), 14);
        System.out.println("ALL PASSED: " + passed);
    }
}
