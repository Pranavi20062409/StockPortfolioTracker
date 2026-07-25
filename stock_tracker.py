# Stock prices
stocks = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGLE": 140,
    "MSFT": 330
}

total = 0

name = input("Enter Stock Name: ").upper()
quantity = int(input("Enter Quantity: "))

if name in stocks:
    total = stocks[name] * quantity
    print("Total Investment =", total)
else:
    print("Stock Not Available")

file = open("result.txt", "w")
file.write("Stock Name : " + name + "\n")
file.write("Quantity : " + str(quantity) + "\n")
file.write("Total Investment : " + str(total))
file.close()

print("Result saved in result.txt")