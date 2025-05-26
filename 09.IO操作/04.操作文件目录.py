import os
# 操作系统名称：如果是posix，说明系统是Linux、Unix或macOS，如果是nt，就是Windows系统。
# print(os.name)
# 注意uname()函数在Windows上不提供，也就是说，os模块的某些函数是跟操作系统相关的。
# print(os.uname())


# 环境变量
# 在操作系统中定义的环境变量，全部保存在os.environ这个变量中，可以直接查看
# print(os.environ)

# 查看当前目录的绝对路径:
print(os.path.abspath('.'))
# 在某个目录下创建一个新目录，首先把新目录的完整路径表示出来:
print(os.path.join('/Users/michael', 'testdir'))
# 创建目录
# os.mkdir(os.path.join(os.path.abspath('.'),'aaa'))
# 删除目录
# os.rmdir(os.path.join(os.path.abspath('.'),'aaa'))
# 拆分路经
# print(os.path.split(os.path.abspath('.')))
# 获取文件扩展名
# print(os.path.splitext(os.path.join('/','aaa.txt')))
# 文件重命名
# os.rename('test.py', 'test.txt')
# 删除文件
# os.remove('1.txt')

# 是否为文件
# os.path.isfile(x)
# 是否为目录
# os.path.isdir(x)