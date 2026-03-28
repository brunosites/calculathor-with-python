number_one = float(input("Type the first number: "))
number_two = float(input("Type the second number: "))
mathematical_operator = input("Type the mathematical operator: ")
if mathematical_operator == "+":
    print("the result is: ", number_one+number_two)
if mathematical_operator == "-":
    print("the result is: ", number_one-number_two)
if mathematical_operator == "*" :
    print("the result is: ", number_one*number_two)
if mathematical_operator == "/":
    print("the result is: ", number_one/number_two)
else :
    print("type a valid operator")