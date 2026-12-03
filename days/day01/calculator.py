first_number=int(input("enter first number:"))
operator=input("enter the operator:")
last_number=int(input("enter the last number:"))

if operator == '+':
    print(first_number+last_number)

elif operator == '-':
    print(first_number-last_number)

elif operator == '*':
    print(first_number*last_number)

elif operator == '/':
    print(first_number/last_number)

else:
    print("invalid operator") 