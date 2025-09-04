# i=1
# while i<=10:
#     print(i)
#     i += 1

# Count down exercise
# i=3
# while i>=0:
#     print(i)
#     i -= 1

# Count=int(input("please enter the countdown number"))
# print('Countdown starting')
# while count >= 0:
#     if count % 2==0:
#         print(count)
#     count-=1

password='james'
userpass=input('Please enter your password: ')
while password != userpass:
    userpass = input('Please enter your password: ')



# Initialize counter                                   Chapter4 Exercise1
number = 1

# Loop until 1000
while number <= 1000:
    if number % 3 == 0:
        print(number)
    number += 1




# Conversion factor                                     Chapter4 Exercise2
INCH_TO_CM = 2.54

while True:
    inches = float(input("Enter length in inches (negative number to quit): "))

    if inches < 0:
        print("Program ended.")
        break

    centimeters = inches * INCH_TO_CM
    print(f"{inches} inches is {centimeters:.2f} centimeters.")
