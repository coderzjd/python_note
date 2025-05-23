name = "aaa"
# 使用_开头定义private变量和函数
# private函数和变量“不应该”被直接引用，而不是“不能”被直接引用，是因为Python并没有一种方法可以完全限制访问private函数或变量
_privatename = "bbb"
def run():
    print(f"{name} is runing")