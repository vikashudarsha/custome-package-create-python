# from package1.module1 import func1
# from package1.module2 import func2
# print(func1())
# Run file 
# python main.py
# Output is :
# This is from module 1

# print(type(func1))

# Output is :
# <class 'function'>

# print(type(func2))
# print(func2())

# Output is :
# <class 'function'>
# This is from module 2

import package1 
print(package1.func1())
print(package1.func2())

# Output is :

# This is from module 1
# This is from module 2