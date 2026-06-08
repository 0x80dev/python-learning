import sys

principle = 0
rate = 0 
time = 0

name = input("enter your name: ")
while name == "":
    print("you didn't enter a name, please try again")
    name = input("enter your name: ")
else:
    print(f"hello {name}")

meow = input(f"do you like cats, {name}? yes/no: ").strip().lower()
while meow not in ["yes", "y", "no", "n"]:
    print("invalid input, please enter yes or no")
    meow = input(f"do you like cats, {name}? yes/no: ").strip().lower()

if meow in ["yes", "y"]:
    print(f"thats great {name}, cats are purrtastic!")
else: 
    print(f"you heretic! {name}, you must like cats!")
    sys.exit()

while True:
    try:
        cats = int(input("how many cats do you have? "))
        if cats >= 0:
            break
        print("try again (numbers cannot be negative)")
    except ValueError:
        print("invalid input, please enter a whole number")
        
print("wow you have " + str(cats) + " cats! Nice cats!")

meow = input("would you like to calculate some kitty interest? yes/no: ").strip().lower()
while meow not in ["yes", "y", "no", "n"]:
    print("invalid option try again!")
    meow = input("would you like to calculate some kitty interest? yes/no: ").strip().lower()

if meow in ["yes", "y"]:
    principle = cats  
    
    while True:
        try:
            rate = float(input("what is the interest rate? "))
            if rate >= 0:  
                break
            print(f"try again {name} numbers cant be negative!")
        except ValueError:
            print(f"invalid input {name}, please enter a number!")

    while True:
        try:
            time = float(input("how many years? "))
            if time >= 0:  
                break
            print(f"try again {name} numbers cant be negative!")
        except ValueError:
            print(f"invalid input {name}, please enter a number!")

    total_kitties = principle * (1 + rate/100) ** time
    print(f"after {time} years, you will have {total_kitties:.2f} kitties, {name}!")

elif meow in ["no", "n"]:  
    print("thats ok, maybe next time!")
    sys.exit()
