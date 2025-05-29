# pwd: 显示当前工作目录的绝对路径
# 示例：pwd

# ls: 列出目录中的文件和子目录
# 示例：ls
# 示例：ls -l  # 以长格式显示文件和目录的详细信息
# 示例：ls -a  # 显示所有文件，包括隐藏文件（以.开头的文件）

# cd: 切换工作目录
# 示例：cd /path/to/directory  # 切换到指定目录
# 示例：cd ..  # 返回上一级目录
# 示例：cd ~  # 返回用户主目录

# mkdir: 创建目录
# 示例：mkdir new_directory  # 创建一个名为new_directory的目录
# 示例：mkdir -p parent/child  # 创建多级目录，如果父目录不存在，会自动创建

# touch: 创建空文件或更新文件的时间戳
# 示例：touch newfile.txt  # 创建一个名为newfile.txt的空文件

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

# grep: 搜索文件中的文本模式
# 示例：grep "pattern" file.txt  # 在file.txt中搜索包含“pattern”的行
# 示例：grep -i "pattern" file.txt  # 忽略大小写搜索

# find: 查找文件或目录
# 示例：find /path/to/search -name "file.txt"  # 在指定路径中查找名为file.txt的文件
# 示例：find . -type d  # 查找当前目录及其子目录中的所有目录

# chmod: 更改文件或目录的权限
# 示例：chmod 755 file.txt  # 设置文件权限为rwxr-xr-x
# 示例：chmod +x script.sh  # 为脚本文件添加可执行权限

# chown: 更改文件或目录的所有者
# 示例：chown user:group file.txt  # 将文件file.txt的所有者更改为用户user，所属组更改为group

# ssh: 通过SSH协议远程登录到服务器
# 示例：ssh user@192.168.1.100  # 使用用户名user登录到IP地址为192.168.1.100的服务器
# 示例：ssh -p 2222 user@192.168.1.100  # 使用自定义端口2222登录到IP地址为192.168.1.100的服务器

# scp: 通过SSH安全地复制文件到远程主机
# 示例：scp file.txt user@192.168.1.100:/path/to/destination  # 将本地文件file.txt复制到远程主机192.168.1.100的指定路径
# 示例：scp user@192.168.1.100:/path/to/file.txt .  # 从远程主机192.168.1.100复制文件到当前目录

# ps: 显示当前运行的进程
# 示例：ps  # 显示当前终端的进程
# 示例：ps aux  # 显示所有进程的详细信息

# top: 实时显示系统中占用资源最多的进程
# 示例：top  # 打开top界面，按q退出

# kill: 终止进程
# 示例：kill 1234  # 终止进程ID为1234的进程
# 示例：kill -9 1234  # 强制终止进程

# history: 查看命令历史记录
# 示例：history  # 显示最近执行的命令
# 示例：!123  # 重新执行命令历史中的第123条命令