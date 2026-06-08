import sys

temp = int(input("what is the temperature outside? "))
raining =  input("is it raining? yes/no").strip().lower()

if raining in ["yes", "y"]:
    raining = True
elif raining in ["no", "n"]:
    raining = False
else: 
    print("invalid input for raining, please enter yes or no.")
    sys.exit()

if temp >= 90 or temp <= 0 or raining: 
    print("event is cancelled")
    sys.exit()

elif temp >= 90 and not raining: 
    print("event is on but be careful of the heat!")
    sys.exit()

elif temp >= 60 and raining == True:
    print("event is on but its raining, be careful!")
    sys.exit()

elif temp >= 60 and not raining:
    print("event is on but its a little chilly, bring a jacket!")
    sys.exit()

else: 
    print("event is on!")
    sys.exit()
