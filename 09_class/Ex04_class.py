
import Ex03_class
m1 = Ex03_class.Member('공유')
m1.show()

print('----------------------')

import Ex03_class as ex03
m1 = ex03.Member('공유')
m1.show()
print('--------------------------')

from Ex03_class import *
m1 = Member("지진")
m1.show()