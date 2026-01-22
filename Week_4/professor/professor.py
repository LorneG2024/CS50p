import random
import sys

def main():
    #this function gets a level, it will be an int with a value 1,2,or 3
    level: int = get_level()
    score = 0
    # this value is the # of questions given, whether correct or not, max value will be 10
    n = 0
    while n < 10:
        # two vars are for getting the math integers, gives 2 ints
        x, y = generate_integer(level)
        # solve the solution and put it in memory to call later, might speed things up also used to clean up if statment checks
        z = x + y
        #trys counter is outside 2nd while loop so it doesn't get reset to 0 every loop
        trys = 0
        # this while loop is the main part of the game, it trys an input and if its an int, check if it equals z or not, handle the case as it is.
        while True:
            try:
                trys +=1
                ans = int(input(f"{x} + {y} = "))
                if ans == z:
                    n += 1
                    score +=1
                    # if user answered correctly, this will break out of 2nd loop to fetch new x and y ints
                    break
                # 3 trys and then the program moves on after printing the answer for user
                elif trys == 3:
                    n += 1
                    print(f"{x} + {y} = {z}")
                    trys = 0
                    break
                else:
                    print("EEE")
                    pass
            except ValueError:
                if trys == 3:
                    n += 1
                    print(f"{x} + {y} = {z}")
                    trys = 0
                    break
                print("EEE")
                pass
            except EOFError:
                sys.exit("exited the game")
    print(f"Score: {score}")


#gets the level the user inputs between 1 and 3, catches errors and reprompts
def get_level():
    levels = [1,2,3]
    while True:
        try:
            user_input = int(input("Level: "))
            if user_input in levels:
                return user_input
        except ValueError:
            pass
        except EOFError:
            print()
            sys.exit("exited the game")

# returns 2 ints depending on level difficulty
def generate_integer(level):
        match level:
            case 1:
                x = random.randint(0,9)
                y = random.randint(0,9)
            case 2:
                x = random.randint(10,99)
                y = random.randint(10,99)
            case 3:
                x = random.randint(100,999)
                y = random.randint(100,999)
        return x, y



if __name__ == "__main__":
    main()
