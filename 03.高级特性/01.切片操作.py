# list切片
# arr[0:3]表示，从索引0开始取，直到索引3为止，但不包括索引3。即索引0，1，2，正好是3个元素
arr = [1,2,3]
print(arr[0:2])
print(arr[:])
print(arr[1:])

# 切片步长
arr = list(range(10))
print(arr[::2])

# tuple切片
tuple1 = (1,2,3)
print(tuple1[1:])

# str切片
s1 = "hellow world"
print(s1[0:2])