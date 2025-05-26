# s = '0'
# n = int(s)
# print(10 / n)


# 1、python3 -m pdb test.py 开启调试模式
#   1、输入命令l来查看代码
#   2、输入命令n可以单步执行代码
#   3、任何时候都可以输入命令p 变量名来查看变量
#   4、输入命令q结束调试，退出程序


# 2、设置一个断点
import pdb
s = '0'
n = int(s)
pdb.set_trace() # 运行到这里会自动暂停
print(10 / n)
