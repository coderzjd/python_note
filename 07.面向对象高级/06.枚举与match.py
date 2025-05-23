from enum import Enum
# 枚举value属性则是自动赋给成员的int常量，默认从1开始计数
Month = Enum('Month', ('Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'))
a = Month.Apr
print(a)
match a:
    case Month.Apr:
        print(111)
    case _:
        print(222)
