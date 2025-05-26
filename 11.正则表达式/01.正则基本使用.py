# 字符串中\需要转译
s = 'ABC\\-001'
# 使用Python的r前缀，就不用考虑转义的问题了
s = r'ABC\-001'

import re
# match()方法判断是否匹配，如果匹配成功，返回一个Match对象，否则返回None
if re.match(r'\d','1') :
    print('匹配成功！')
else:
    print('匹配失败！')

# 正则捕获分组
info  = re.match(r'^(\d{3})-(\d{3,8})$', '010-12345')
print(info)
print(info.group())
print(info.group(1))
print(info.group(2))



