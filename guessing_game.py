import random


def game_decision():
    while True:
        print("")
        decision = input("(P) Play or (E) Exit :")
        if decision in ("P", "p"):
            level =  get_level("Enter the level:")
            target = number_target(level)
            # Debug - Reveal Target Value
            # print("Target Number is:", target)
            game_start(target, level)
            
        elif decision in ("E", "e"):
            return "Game Exited !"
        else: 
            print("Invalid - Please Choose Valid Input") 

# Game-Logic repeated asking until guessed corretly
def game_start(target, level):
    count = 3
    while count > 0:
        user_number = user_guess("Guess the number:", level)
        count -= 1
        if count > 0:
            status_message = check_number(target, user_number)
            print(status_message)
        if user_number == target:
            break
        elif count == 0:
            print(f"GAME OVER ! The Mystery Number was :{target}")
        else:
            print(f"Oops! you guessed Wrong, remaining {count}")
            
            
# Validation of User-Input and the Gussing Number(Target)
def check_number(target, user_num):
   if user_num == target:
      return f"Congragulation You Guessed It!! Number was {target}"
   elif user_num < target:
      return "The Target number is Higher !"
   elif user_num > target:
      return "The Target number is Lower !"

# Taking User Gussing Number
def user_guess(prompt: str, level):
    while True:
        user_num = (input(prompt))
        try:
            user_num = int(user_num)
            if level == "1":
                if 0 <= user_num <= 10 :
                    return user_num   
                else:
                    print("Out of range! Please guess between 0 and 10")
            elif level == "2":
                if 0 <= user_num <= 50:
                    return user_num
                else:
                    print("Out of range! Please guess between 0 and 50")
            elif level == "3":
                if 0 <= user_num <= 100:
                    return user_num
                else:
                    print("Out of range! Please guess between 0 and 100")                
        except ValueError:
            print("Oops, that doesn't look like a whole number. Please try again!")   
        

    

# Computer Choose the Random Gussing Number
def number_target(level):
    if level == "1":
        target = random.randint(0,10)
    elif level == "2":
        target = random.randint(0,50)
    elif level == "3":
        target = random.randint(0,100)

    return target

# User Choose the Level btw Easy, Mid, Hard
def get_level(prompt: str): 
    print("-----LEVELS-----")
    print("1.Easy 0-10")
    print("2.Medium 0-50")
    print("3.Hard 0-100")
    while True:
      level = input(prompt)
      if level in ("1", "2", "3"):
        break
      else:
         print("Please Choose the Valid Level Input")
    
    return level
        

def main():
    game_msg = game_decision()
    print(game_msg)

    
if __name__ == "__main__":
   main()