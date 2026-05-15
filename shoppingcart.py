# shoppping cart program

foods = []
prices = []
total = 0

while True:
    item = input("Enter the item to buy (q to quit):")
    if item.lower() == "q":
        break
    else:
        price = float((input(f"Enter the price of {item}:$")))
        foods.append(item)
        prices.append(price)

print("----------------------------")
for x in range(len(foods)):
    print(f'{foods[x]}:{prices[x]}')
    total += prices[x]
print("----------------------------")
print(f"Total: ${total:.2f}")