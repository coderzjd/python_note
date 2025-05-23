# sorted基本使用
arr = [1,-8,3]
print(sorted(arr))
print(sorted(arr,key=abs))
print(sorted(arr,key=abs,reverse=True))

# sorted自定义key函数
arr2 = [('Bob', 75), ('Adam', 92), ('Bart', 66), ('Lisa', 88)]
def by_score(t):
    return t[1]
L2 = sorted(arr2, key=by_score)
print(L2)