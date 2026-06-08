import sys


age = int(input("how old are you? ")) 

if age >= 100:
    print("you are old")
    input("how did you do it?:")
    print("wow thats amazing!")
    input("press enter to exit..)")
    print("goodbye!")

elif age >= 18:
    print("you are an adult")
    input("what do you do for fun?:")
    print("that sounds fun!")
    sys.exit()

else: 
    print("you are a child thats gross!")
    sys.exit()
