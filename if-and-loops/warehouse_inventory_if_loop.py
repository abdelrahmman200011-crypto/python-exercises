stock = [15, 0, 32, 0, 8, 0, 12]
index=1
for x in stock :
    if x == 0:
       
        print(str(index) + "- Out of stock")
        index+= 1
    else:
        print(str(index) + "- In stock: " + str(x))
        index+= 1
    