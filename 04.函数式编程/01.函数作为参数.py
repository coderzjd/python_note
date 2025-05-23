# 函数作为参数
def foo(m,n,fn):
    return fn(m)+fn(n)
print(foo(-1,-2,abs))
