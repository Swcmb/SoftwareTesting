import math


def calculateBorrowDays(reader_type, book_type, no_overdue):
    """
    计算图书馆借阅时长
    :param reader_type: 读者类型 (0=学生, 1=教师, 2=管理员)
    :param book_type: 书籍类型 (0=普通图书, 1=工具书, 2=特藏图书)
    :param no_overdue: 近3个月无逾期记录 (True/False)
    :return: 借阅天数，参数非法返回-1
    """
    # 参数合法性检查
    if reader_type not in [0, 1, 2] or book_type not in [0, 1, 2]:
        return -1

    # 基础借阅时长计算
    if reader_type == 0:  # 学生
        if book_type == 0:  # 普通图书
            base_days = 30
        elif book_type == 1:  # 工具书
            base_days = 15
        else:  # 特藏图书
            base_days = 7
    elif reader_type == 1:  # 教师
        if book_type == 0:  # 普通图书
            base_days = 60
        elif book_type == 1:  # 工具书
            base_days = 30
        else:  # 特藏图书
            base_days = 15
    else:  # 管理员
        base_days = 90

    # 延期规则处理
    if no_overdue:
        # 无逾期记录，增加50%，向上取整
        result = math.ceil(base_days * 1.5)
    else:
        # 有逾期记录，减少20%，向下取整，最低不低于7天
        result = math.floor(base_days * 0.8)
        result = max(result, 7)

    return result