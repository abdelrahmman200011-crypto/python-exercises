total_sales = 0


while True:
    
    price = float(input(" Enter the price of the item (or 0 to finish the day): "))
    
   
    if price == 0:
        break
    else:
        # إضافة السعر الجديد للإجمالي
        total_sales += price


print("Total sales for the day is: " + str(total_sales))