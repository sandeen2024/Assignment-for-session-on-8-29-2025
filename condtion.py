# Class practice
a = int(input("enter a number:"))
if a <0>1000:
    print('Negative')

if a>0>1000:
    print('Positive')

if a == 0:
    print('zero')

if a >=1000:
    print("large integer")

if a <=-1000:
    print("small integer")



# Zander size limit in centimeters                                             Chapter3 Exercise1
SIZE_LIMIT = 42

# Ask the user for the length of the zander
length = int(input("Enter the length of the zander in centimeters: "))

# Check if the fish meets the size limit
if length < SIZE_LIMIT:
    short_by = SIZE_LIMIT - length
    print(f"The zander is {short_by} cm below the size limit.")
    print("You must release the fish back into the lake.")
else:
    print("The zander meets the size limit. You may keep the fish.")



# Ask the user for the cabin class                                             Chapter3 Exercise2
cabin_class = input("Enter the cabin class (LUX, A, B, C): ").upper()

# Check the cabin class and print description
if cabin_class == "LUX":
    print("Upper-deck cabin with a balcony.")
elif cabin_class == "A":
    print("Above the car deck, equipped with a window.")
elif cabin_class == "B":
    print("Windowless cabin above the car deck.")
elif cabin_class == "C":
    print("Windowless cabin below the car deck.")
else:
    print("Invalid cabin class.")



# Ask the user for biological gender                                           Chapter3 Exercise3
gender = input("Enter biological gender (male/female): ").lower()

# Ask for hemoglobin value
hemoglobin = float(input("Enter hemoglobin value (g/l): "))

# Check values according to gender
if gender == "female":
    if hemoglobin < 117:
        print("Hemoglobin value is low.")
    elif hemoglobin <= 155:
        print("Hemoglobin value is normal.")
    else:
        print("Hemoglobin value is high.")
elif gender == "male":
    if hemoglobin < 134:
        print("Hemoglobin value is low.")
    elif hemoglobin <= 167:
        print("Hemoglobin value is normal.")
    else:
        print("Hemoglobin value is high.")
else:
    print("Invalid gender entered.")



# Ask the user for a year                                                      Chapter3 Exercise4
year = int(input("Enter a year: "))

# Check leap year rules
if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
    print(f"{year} is a leap year.")
else:
    print(f"{year} is not a leap year.")




