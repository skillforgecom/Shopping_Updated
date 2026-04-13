items = []
prices = []
quantities = []
grand_total = 0
item = ""

#Adding to our shopping basket
while item != "end":
    item = input("What do you want to add: ")
    if item != "end":
        price = float(input(f"Enter price for {item}: "))
        quantity = int(input(f"Enter quantity of {item}: "))
        items.append(item)              #[maggi,salt,pen]
        quantities.append(quantity)     #[5,3,15]
        prices.append(price)            #[1.25,2.30,2]
        grand_total += (price * quantity)
        #grand_total += total


#Printing the receipt
if(len(items)> 0):
    print("******************RECEIPT**********************")
    i = 0 #0,1,2, 3
    while i < len(items):
        print(f"{items[i]} -> X{quantities[i]}: @${prices[i]:.2f} -> Total: ${(prices[i] * quantities[i]):.2f}")
        i+=1
        #i = i + 1

    print('')
    print("*************************************************")
    print(f"Grand total: ${grand_total: .2f}")

