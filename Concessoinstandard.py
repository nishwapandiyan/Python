menu = {
    "pizza":3.00,
    "nachos":4.50,
    "popcorn":6.00,
    "fries":2.50,
    "chips":1.00
}

cart = []
total = 0

print("-------MENU-------")
for key,value in menu.items():
    print(f"{key:10}:${value:.2f}")
print("------------------")

while True:
    food = input("Select the food or q for quiet:").lower()
    if food == "q":
        break
    elif menu.get(food) is not None:
        cart.append(food)
print("-----Your Order----")
for food in cart:
       price = menu.get(food)
       total += price
       print(f"{food:10}:${price:.2f}")
print("-------------------")
print(f"Your total is:${total:.2f}")