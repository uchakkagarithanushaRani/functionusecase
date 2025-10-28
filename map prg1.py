qty=[12,2,3,4,6,9]
price=[100,200,400,670,567,450]
price_qty=map(lambda x,y:x*y,qty,price)
print(list(price_qty))