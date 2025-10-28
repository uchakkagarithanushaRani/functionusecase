gst=0.18
price=[100,200,300,420,750]
newprice=[]
for x in price:
    newprice.append((gst*x)+x)
print(newprice)

