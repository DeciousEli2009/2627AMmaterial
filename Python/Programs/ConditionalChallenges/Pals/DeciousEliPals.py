print("Hey i am Eli Decious and this is my program to check if ANY 3 digit number is a palindrome. A palindrome is a number that is the same backwards and forwards! I hope you enjoy!!!")

userNumber = int(input("Enter a 3 digit number: "))
#forces user to take a 3 digit number
while userNumber < 100 or userNumber > 999: 
    userNumber = int(input("Please enter a 3 digit number."))

first = userNumber // 100 # takes the first digit by dividing it by 100 and removing any decimal
last = userNumber % 10 # gets the last digit by taking the leftover after dividing by 10


#main check on if the first number = last number
if first == last:
    print(f"{userNumber} is a palindrome!")
else:
     print(f"{userNumber} is not a palindrome.")













