print("Hello! I am Eli Decious and this is my speed ticket generator. I hope that you are never using this to calculate a real ticket!!!")

bday = input("The officer checks your ID, is today your birthday? yes(y) or no(n)")
speed = int(input("The officer clocks his speedometer, how fast were you going?"))

if bday == "y":
    speed -= 5

if speed <= 60:
    ticketType = 0

elif speed <= 80:
    ticketType = 1

else:
    ticketType = 2
print("\n"*10)

if ticketType == 0:
    ticket = "0$! You're a responsible driver! No tickets for you!!"
elif ticketType == 1:
    ticket = "50$ Yikes!! Thats gonna be annoying to explain to your family!!"
else:
    ticket = "AHHHH 8000$!! WHAT WERE YOU THINKING WHY WERE YOU GOING SO FAST??!?!?!?!"
print(f"The officer comes over and hands you the ticket, {ticket}")



















