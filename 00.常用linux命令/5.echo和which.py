# echo: 在终端输出文本或变量内容
# 示例：echo "Hello, World!"  # 输出字符串"Hello, World!"到终端

# echo可以输出变量的值
# 示例：echo $HOME  # 输出环境变量HOME的值，通常是用户的主目录

# echo可以将内容输出到文件
# 示例：echo "This is a test" > file.txt  # 将字符串"This is a test"写入到file.txt文件中，覆盖原有内容
# 示例：echo "This is another line" >> file.txt  # 将字符串"This is another line"追加到file.txt文件的末尾

# echo可以输出带转义字符的字符串
# 示例：echo -e "Hello\nWorld"  # 输出"Hello"和"World"，其中\n表示换行
# 示例：echo -e "Hello\tWorld"  # 输出"Hello"和"World"，其中\t表示制表符



# which: 用于查找可执行文件的完整路径

# 示例：which command_name
# 说明：查找名为command_name的可执行文件的完整路径
# 示例：which ls
# 输出：/bin/ls  # 表示ls命令的完整路径是/bin/ls