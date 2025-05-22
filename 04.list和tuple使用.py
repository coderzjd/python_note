# list是一种有序的集合，可以随时添加和删除其中的元素。
# 1、元素类型可以不一致
arr = [1,"1",1.1]
print(arr)
print(len(arr))
print(arr[0])
arr[0] = 11
print(arr[0])
print(arr[-1])
print(arr[len(arr)-1])
# 追加元素
arr.append(998)
print(arr)
# 默认删除最后一个
arr.pop()
print(arr)
# 删除指定位置
arr.pop(0)
print(arr)

print('=======================')
# tuple。tuple和list非常类似，但是tuple一旦初始化就不能修改
t1 = (1,2,3)
print(t1)
print(t1[0])
# tuple存储基础数据类型无法修改回报错
# t1[0] = 11
t2 = (1,2,[1])
# tuple存储非基础数据类型可以修改（类似js中的const）
t2[2].append(2)
print(t2)
