from functions import *
while True:
	print("welcome,what do you want to do")
	print(1, "Addition")
	print(2, "Subtraction")   
	print(3, "Multiplication")
	print(4, "Division")
	print(5, "Exit")

	choice = input("Enter your choice :")
	num1 = float(input("Enter Number 1 : "))
	num2 = float(input("Enter Number 2 : "))   

	if choice == '1':
		Addition(num1,num2)
	elif choice == '2':
		Subtraction(num1,num2)
	elif choice == '3':
		Multiplication(num1,num2)
	elif choice == '4':
		Division(num1,num2)
	elif choice == '5':
		break
	else:
		print("Invalid Choice")

