from collections import namedtuple

Product =namedtuple('Product',['id','name','price'])
p1=Product(100,'desktop',56000)
print(p1.name)