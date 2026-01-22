import random
import sys
def main():
    level = get_level()
    number_picked = guess(level)
    while True:
        try:
            user_guess = int(input("Guess: "))
            if user_guess > 0:
                match user_guess:
                    case user_guess if user_guess == number_picked:
                        sys.exit("Just right!")
                    case user_guess if user_guess > number_picked:
                        print("Too large!")
                        pass
                    case user_guess if user_guess < number_picked:
                        print("Too small!")
                        pass
            else:
                pass
        except ValueError:
            pass
        except KeyError:
            pass
        except EOFError:
            sys.exit("safe exit")


def get_level():
    while True:
        try:
            n = int(input("Level: "))
            if n > 0:
                return n
        except ValueError:
            pass
        except KeyError:
            pass
        except EOFError:
            sys.exit("exited the game")

def guess(n):
    return random.randint(1,n)

if __name__ == "__main__":
    main()
