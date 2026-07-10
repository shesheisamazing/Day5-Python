costPrice= float(input("Enter the actual product price. "))
sellingPrice= float(input("Enter the selling amount. "))
if sellingPrice>costPrice:
    amount= sellingPrice-costPrice
    print("Total profit is ", amount)
else:
    print("No profit.")
