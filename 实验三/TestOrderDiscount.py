from OrderDiscount import OrderDiscount
import pandas as pd


class OrderDiscountTest:
    def __init__(self):
        self.order = OrderDiscount()

    def run_tests(self):
        # 定义测试用例集，覆盖4种逻辑覆盖标准
        test_cases = [
            # 用例ID, 覆盖条件, 判定取值, amount, level, is_first, 预期折扣, 预期实付
            ("TC-01", "C1=T,C3=T", "D1=T,D3=T", 1200, 2, True, 0.9, 1080.00),
            ("TC-02", "C1=T,C4=T,C5=T", "D1=T,D4=T,D5=T", 1200, 1, True, 0.92, 1104.00),
            ("TC-03", "C1=T,C4=T,C5=F", "D1=T,D4=T,D5=F", 1200, 1, False, 0.95, 1140.00),
            ("TC-04", "C1=T,C7=T,C5=T", "D1=T,D7=T,D5=T", 1200, 0, True, 0.95, 1140.00),
            ("TC-05", "C1=T,C7=T,C5=F", "D1=T,D7=T,D5=F", 1200, 0, False, 1.0, 1200.00),
            ("TC-06", "C2=T,C3=T", "D2=T,D3=T", 800, 2, True, 0.92, 736.00),
            ("TC-07", "C2=T,C4=T,C5=T", "D2=T,D4=T,D5=T", 800, 1, True, 0.95, 760.00),
            ("TC-08", "C2=T,C4=T,C5=F", "D2=T,D4=T,D5=F", 800, 1, False, 1.0, 800.00),
            ("TC-09", "C2=T,C7=T", "D2=T,D7=T", 800, 0, True, 1.0, 800.00),
            ("TC-10", "C6=T,C3=T", "D6=T,D3=T", 300, 2, True, 1.0, 300.00),
            ("TC-11", "C6=T,C4=T", "D6=T,D4=T", 300, 1, False, 1.0, 300.00),
            ("TC-12", "C6=T,C7=T", "D6=T,D7=T", 300, 0, True, 1.0, 300.00),
        ]

        results = []
        for case_id, cover_cond, decision_val, amount, level, is_first, exp_discount, exp_amount in test_cases:
            actual_amount = self.order.calculate_discount(amount, level, is_first)
            status = "通过" if abs(actual_amount - exp_amount) < 0.01 else "失败"

            # 计算实际折扣（用于验证）
            actual_discount = round(actual_amount / amount, 2) if amount > 0 else 1.0

            results.append({
                "用例ID": case_id,
                "覆盖条件": cover_cond,
                "判定取值": decision_val,
                "amount": amount,
                "level": level,
                "isFirst": is_first,
                "预期折扣": exp_discount,
                "预期实付": exp_amount,
                "实际实付": actual_amount,
                "实际折扣": actual_discount,
                "测试结果": status
            })

        # 创建DataFrame显示结果
        df = pd.DataFrame(results)
        return df


# 执行测试
if __name__ == "__main__":
    tester = OrderDiscountTest()
    result_df = tester.run_tests()

    # 显示详细测试结果
    pd.set_option('display.max_columns', None)
    pd.set_option('display.width', 1000)
    print(result_df.to_string(index=False))
    result_df.to_csv("test_result.csv", index=False, encoding='utf-8-sig')