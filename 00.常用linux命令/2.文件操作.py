# cp: 复制文件或目录
# 示例：cp file1.txt file2.txt  # 复制file1.txt为file2.txt
# 示例：cp -r directory1 directory2  # 复制整个目录directory1到directory2

# mv: 移动文件或目录，也可以用于重命名
# 示例：mv file1.txt /path/to/destination  # 将file1.txt移动到指定路径
# 示例：mv oldname.txt newname.txt  # 将文件oldname.txt重命名为newname.txt

# rm: 删除文件或目录
# 示例：rm file.txt  # 删除文件file.txt
# 示例：rm -r directory  # 递归删除目录及其内容
# 示例：rm -f file.txt  # 强制删除文件，不提示确认

# cat: 查看文件内容，也可以用于合并文件
# 示例：cat file.txt  # 显示file.txt的内容
# 示例：cat file1.txt file2.txt > combined.txt  # 将file1.txt和file2.txt的内容合并到combined.txt

# less: 分页查看文件内容
# 示例：less file.txt  # 逐页查看file.txt的内容，按Enter键滚动，按q退出

# more: 分页查看文件内容
# 示例：more file.txt  # 逐页查看file.txt的内容，按Enter键滚动，按q退出

# grep: 搜索文件中的文本模式
# 示例：grep "pattern" file.txt  # 在file.txt中搜索包含“pattern”的行
# 示例：grep -i "pattern" file.txt  # 忽略大小写搜索


# find: 查找文件或目录
# 示例：find /path/to/search -name "file.txt"  # 在指定路径中查找名为file.txt的文件
# 示例：find . -type d  # 查找当前目录及其子目录中的所有目录