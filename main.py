#My name: Aaron Zarate-Prado
#Who I collabortaed with: nobody

print("This is the math calculator program")   
choice = input("Do you want to add or subtract? ")
number_1_str = input("Enter the first number: ")
number_2_str = input("Enter the second number: ")
number_1_str = int(number_1_str)
number_2_str = int(number_2_str)
if choice == 'add':
    result = number_1_str + number_2_str
elif choice == 'subtract':
    result = number_1_str - number_2_str
print("The answer is:",result)