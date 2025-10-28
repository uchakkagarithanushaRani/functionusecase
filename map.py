gst=0.18
price=[100,200,300,420,750]
new_price=[]
new_price=map(lambda x:(x*gst)+x,price)
print(list(new_price))