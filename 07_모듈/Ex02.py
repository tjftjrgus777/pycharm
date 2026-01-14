# import Ex01
# Ex01.abc()
# Ex01.xyz()

print('--------------')

import Ex01 as e # 별칭이 있으면 반드시 사용해야 함
e.abc()
e.xyz()

print('----------------')

# from Ex01 import abc,xyz
from Ex01 import * # 모든 함수를 사용할때 사용함
abc()
xyz()


print('===============')
import Ex03
Ex03.func()

print('----------------')
import Ex03 as ex
ex.func()
print('----------')

from Ex03 import *
func()
print(__name__)













