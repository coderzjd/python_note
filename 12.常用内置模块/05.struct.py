# struct
# struct的pack函数把任意数据类型变成bytes：
import struct
# >表示字节顺序是big-endian，也就是网络序，I表示4字节无符号整数
print(struct.pack('>I', 10240099))