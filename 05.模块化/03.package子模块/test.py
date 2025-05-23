import module_a
from module_a import aaa
from module_a import bbb as bbb_rename
from module_a import (ccc,ddd as ddd_rename)
module_a.run()
aaa.run()
bbb_rename.run()
ccc.run()
ddd_rename.run()