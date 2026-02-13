import random
import os
from openai import OpenAI

def get_Word():
    client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key = "API_KEY"
        )
    response = client.chat.completions.create(
        model="openrouter/aurora-alpha",
        messages=[{
            "role" : "user",
            "content" : "Give a single word of 6 characters(Topics of use : food, clothes, pens and more). Do give anything extra."
        }],
    )


    word = response.choices[0].message.content
    word = word.lower()
    return word

word = get_Word()
present_guess = ["_"] * len(word)
print(word)
print("Welcome to Word Guessing game or Hangman")

while True:
    guess = input("Guess the letter in the word: ").lower()
    print(guess)

    for i in range(len(word)):
        if word[i] == guess:
            present_guess[i] = guess
            print('Great guess!', present_guess)
        if "_" not in present_guess:
            print('\nCongratulations!! You guessed the word: ' + word)
            quit()
