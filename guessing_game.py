import random

def guessing_game():
    print("welcome to guessing game!")
    secret_number=random.randint(1,100)
    attempts=0
    while True:
        try:
             guess=int(input("enter your number:"))
             attempts+=1
             if guess == 0:
                    print("Existing the game good bye!")
                    break
             else:
                if guess<0 or guess>100:
                      print("please! enter the number between 1 to 100")
                      continue
                if secret_number<guess:
                      print("thie  number tou entered the nuumber its too high ,try again!")
                elif secret_number>guess:
                     print("the number you enterd the number its too low, try again!")
             

                else:
                     print(f"congratulation!  you guessed a number in {attempts}attempts!")
                     break


        except ValueError:
                    print("invalid input!please enter a number!")
guessing_game()          
