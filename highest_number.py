def highest_number (num1, num2, num3) :
    
    if num1 >= num2 and num1 >= num3 :
        highest_number = num1
            
    if num2 >= num1 and num3 >= num2 :
        highest_number = num3
        
    if num3 >= num1 and num2 >= num3 :
        highest_number = num2
        
    return highest_number

first_number = int (input("Enter the first number:"))
second_number = int (input("Enter the second number:"))
third_number = int (input ("Enter the third number:"))

print("The highest is " + str(highest_number(first_number, second_number, third_number)))