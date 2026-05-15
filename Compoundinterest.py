principle=0
time=0
rate =0

while principle<=0:
    principle = int(input("Enter principle Amount:"))
    if principle<=0:
        print("Principle should not be zero")

while time<=0:
    time = int(input("Enter time:"))
    if time<=0:
        print("Time should not be zero")

while rate<=0:
    rate = int(input("Enter the rate:"))
    if rate<=0:
        print("Rate should not be zero")
total = principle * pow(1+(rate/100),time)
print(f"The Interest is:{total:.2f}")