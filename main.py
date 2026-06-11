import random
import time

from functions import load_words, build_display, check_word, clear_screen, introduction, correct, incorrect
from spiderDraw import spider_0, spider_1, spider_2, spider_3, spider_4, spider_5, spider_6

SPIDER_STAGES = [spider_0, spider_1, spider_2, spider_3, spider_4, spider_5, spider_6]
MAX_WRONG = 6

introduction(input("Your name: "))

def play_round():
    words = load_words("words.txt")
    secret = random.choice(words).upper()
    correct = []
    incorrect = []
    guessed_letters = []
    wrong = 0
    game = True

    while game:
      print(SPIDER_STAGES[len(incorrect)]())

      print(build_display(secret, correct))

      check_word(correct, incorrect, secret, 0)

      if len(incorrect) >= 6:
           print("You lose!")
           print("The word was:", secret)
           game = False

      elif "_" not in build_display(secret, correct):
           print("You win!")
           game = False

      time.sleep(1)
      clear_screen()

def main():
    # TODO (L17): play_round() inside a play-again loop.
    play_round()
    again = input("Do you want to play again? (y/n): ")
    if again == "y":
        correct.clear()
        incorrect.clear()
        tries = 0
        words = load_words("words.txt")
        game = True
    else:
        print("Thanks for playing")
        game = False

while __name__ == "__main__":
    main()
