class OrderDiscount:
    def calculate_discount(self, amount, level, is_first):
        """
        计算订单折扣后的实付金额
        :param amount: 订单金额
        :param level: 会员等级 (0=普通, 1=银卡, 2=金卡)
        :param is_first: 是否首次下单 (True/False)
        :return: 实付金额，保留2位小数
        """
        discount = 1.0  # 默认无折扣

        if amount >= 1000:
            if level == 2:  # 金卡会员
                discount = 0.9
            elif level == 1:  # 银卡会员
                if is_first:
                    discount = 0.92
                else:
                    discount = 0.95
            else:  # 普通会员 (level == 0)
                if is_first:
                    discount = 0.95
                else:
                    discount = 1.0

        elif amount >= 500:  # 500 <= amount < 1000
            if level == 2:  # 金卡会员
                discount = 0.92
            elif level == 1:  # 银卡会员
                if is_first:
                    discount = 0.95
                else:
                    discount = 1.0
            else:  # 普通会员
                discount = 1.0

        else:  # amount < 500
            discount = 1.0

        # 计算实付金额并保留2位小数
        final_amount = amount * discount
        return round(final_amount, 2)