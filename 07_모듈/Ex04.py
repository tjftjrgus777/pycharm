import pkg.Ex01

print('덧셈:',pkg.Ex01.add(10,20))
print('뺄셈:',pkg.Ex01.sub(10,20))

import pkg.Ex01 as ex04

print('덧셈:',ex04.add(10,20))
print('뺄셈:',ex04.sub(10,20))

from pkg.Ex01 import *
print('덧셈:',add(10,20))
print('뺄셈:',sub(10,20))