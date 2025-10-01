
# Online Python - IDE, Editor, Compiler, Interpreter
print("Hello user, what is your name?")

name= input("Name:")
print("Hello, "+ name + "nice to meet you")

print("How old are you?")
user_input = input("Age:")

if int(user_input) < 10:
    print("Wow" + user_input + "is a pretty young age")

elif int(user_input) < 15:
    print("Oh cool" + user_input + "is a fun age")

elif int(user_input) <=18:
    print("Is High school fun")
    response = input("Response (yes/no): ")
    if response.lower() == "yes":
        print("That's awesome")
    else:
        print("That's unfortunate")    
    
elif int(user_input) <= 22:
    print("Is College fun")
    response = input("Response (yes/no):")
    if response.lower() == "yes":
        print("That's awesome")
    else:
        print("That's unfortunate")

elif int(user_input) <= 58:
    print("Is the work life fun?")
    response = input("Response (yes/no):")
    if response.lower() == "yes":
        print("That's awesome")
    else:
        print("That's unfortunate")

elif int(user_input) <= 100:
    print("Oh wow "+ user_input + " is a pretty big age")

elif int(user_input) > 100 and int(user_input) < 150:
    print("WOWWWW! " + user_input + " is a realllyyy big age")

else:
    print(user_input + " is not a vaild age try again.")
    
print("Hey" + name + " what is your favorite holiday?")
holiday = input("Holiday: ")

if holiday.lower() == "halloween":
    print("Wow that is a pretty scary holiday")

elif holiday.lower() == "christmas":
    print("What a jolly holiday")

elif holiday.lower() == "thanksgiving":
    print("I heard the Turkey is pretty good")

elif holiday.lower() == "easter":
    print("How many easter eggs did you find? (This is only a rhetorical question)")

elif holiday.lower() == "new years":
    print("Did you make any new years resolutions?")

elif holiday.lower() == "labor day":
    print("This one is kinda boring. But hey its a day off work/school")

else:
    print(holiday + " sounds like a fun holiday!")
    
