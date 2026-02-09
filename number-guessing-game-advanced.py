import random

def end():

if user == ran_num :  
      
    print(f"Congratulations you win!\nYou took {trys} attempts")  
      
else :  
      
    print("You ran out of attempts\nYou loose!")

ran_num = random.randint(1, 101)

print("Welcome to the number guessing game!\nStart guessing -->")
trys = 1
while True:

try :  
  
    user = int(input())  
      
except :  
      
    print("Please enter a valid number.")  
    continue   
  
if trys < 7 and user != ran_num:  
      
    if user < ran_num :  
      
        print(f"Higher!\nYou have {7 - trys} trys left.")  
      
    elif user > ran_num :  
      
        print(f"Lower!\nYou have {7 - trys} trys left.")  
      
else :  
      
    end()  
      
    a = input("Do you want to play again\nY/N")  
      
    if a == "Y" :  
          
        trys = 0  
        ran_num = random.randint(1, 101)  
          
        print("Your playing again\nStart guessing -->")  
          
        continue   
          
    else :   
      
        print("Thank you for playing")  
        break  
      
trys += 1
