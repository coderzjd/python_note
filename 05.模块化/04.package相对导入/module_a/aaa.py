# 能在package内使用相对导入
from .bbb import run_bb;

def run():
    run_bb()
    print('aaa is runing')