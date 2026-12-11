sum = 0
quantity = 0

while True:
	number = input("Enter a number(or type quit): ")
	if number == "quit":
		break
	sum += float(number)
	quantity += 1 

if quantity > 0:
	print("Sum: ", sum)
	print("Quantity if onputed numbers: ", quantity)
	print("Mean: ", sum/quantity)
else:
	print("Zero inputed numbers")