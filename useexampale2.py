#import mymodule2

#from mymodule2 import *

import mymodule2 as my# sort

print(f"PRODUCT PRICE={my.PRODUCT_PRICE}")

from mymodule2 import DISCOUNT#particular

print("DISCOUNT=",DISCOUNT)