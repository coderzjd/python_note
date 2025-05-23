# 偏函数
print(int("8"))
print(int('a', 16))
import functools
# functools.partial的作用就是，把一个函数的某些参数给固定住（也就是设置默认值），返回一个新的函数，调用这个新函数会更简单。
# 固定了关键字参数
int2 = functools.partial(int, base=2)
print(int2('0100'))
# 固定了可变参数
max_compare_10 = functools.partial(max,10)
print(max_compare_10(6))
print(max_compare_10(11))
