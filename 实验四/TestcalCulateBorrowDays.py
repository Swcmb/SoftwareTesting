from CalculateBorrowDays import calculateBorrowDays
import pandas as pd


class CalculateBorrowDaysTest:
    def __init__(self):
        self.calculator = calculateBorrowDays

    def run_tests(self):
        # 定义测试用例集（数组格式，每行一个测试用例）
        test_cases = [
            ["TC-01", "2→3→21", 3, 0, True, -1],
            ["TC-02", "2→4→6→8→15→16→20→21", 0, 0, True, 45],
            ["TC-03", "2→4→6→9→15→17→18→20→21", 0, 1, False, 12],
            ["TC-04", "2→4→6→10→15→17→18→19→20→21", 0, 2, False, 7],
            ["TC-05", "2→4→5→7→11→15→16→20→21", 1, 0, True, 90],
            ["TC-06", "2→4→5→7→12→15→17→18→20→21", 1, 1, False, 24],
            ["TC-07", "2→4→5→14→15→17→18→20→21", 2, 2, False, 72]
        ]

        results = []
        for test_case in test_cases:
            actual_result = self.calculator(
                test_case[2],  # readerType
                test_case[3],  # bookType
                test_case[4]   # noOverdue
            )
            status = "通过" if actual_result == test_case[5] else "失败"  # 预期结果

            results.append({
                "用例ID": test_case[0],      # 用例ID
                "覆盖路径": test_case[1],     # 覆盖路径
                "readerType": test_case[2],   # readerType
                "bookType": test_case[3],     # bookType
                "noOverdue": test_case[4],    # noOverdue
                "预期结果": test_case[5],     # 预期结果
                "实际结果": actual_result,
                "状态": status
            })

        # 创建DataFrame显示结果
        df = pd.DataFrame(results)
        return df


# 执行测试
if __name__ == "__main__":
    tester = CalculateBorrowDaysTest()
    result_df = tester.run_tests()

    # 显示详细测试结果
    pd.set_option('display.max_columns', None)
    pd.set_option('display.width', 1000)
    print(result_df.to_string(index=False))
    result_df.to_csv("test_result.csv", index=False, encoding='utf-8-sig')