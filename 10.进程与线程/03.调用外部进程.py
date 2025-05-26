
# 运行命令行
import subprocess
print('$ echo hellow_subprocess')
r = subprocess.call(['echo', 'hellow_subprocess'])
print('Exit code:', r)

