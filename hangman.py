# imports
import random

# all possible words for hangman game
word_list = ["aardvark", "baboon", "camel"]

# random selection of chosen word for round of hangman
chosen_word = random(word_list)

print(chosen_word)
