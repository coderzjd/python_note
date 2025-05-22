def foo(x):
    y = x + 1
    z = x + 2
    # Python的函数返回多值其实就是返回一个tuple
    return x,z
print(foo(1))
# 相对于返回值的解构
y,z = foo(2)
print(y,z)
