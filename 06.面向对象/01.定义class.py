# 定义class
class Student(object):
    # 构造函数
    def __init__(self, name, score):
        self.name = name
        self.score = score

    # 在类中定义的函数只有一点不同，就是第一个参数永远是实例变量self,仍然可以用默认参数、可变参数、关键字参数和命名关键字参数
    def print_score(self):
        print('%s: %s' % (self.name, self.score))

s1 = Student('张三',80)
s1.print_score()