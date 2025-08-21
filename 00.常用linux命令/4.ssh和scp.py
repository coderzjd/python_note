# ssh: 通过SSH协议远程登录到服务器
# 示例：ssh user@192.168.1.100  # 使用用户名user登录到IP地址为192.168.1.100的服务器
# 示例：ssh -p 2222 user@192.168.1.100  # 使用自定义端口2222登录到IP地址为192.168.1.100的服务器

# scp: 通过SSH安全地复制文件到远程主机
# 示例：scp file.txt user@192.168.1.100:/path/to/destination  # 将本地文件file.txt复制到远程主机192.168.1.100的指定路径
# 示例：scp user@192.168.1.100:/path/to/file.txt .  # 从远程主机192.168.1.100复制文件到当前目录

# ssh 免密码登录配置：
# 1. 在本地生成SSH密钥对（如果还没有的话）：
# ssh-keygen -t rsa -b 2048
# 2. 将公钥复制到远程主机：(windows下可以使用Git Bash或其他终端)
# ssh-copy-id user@192.168.1.100