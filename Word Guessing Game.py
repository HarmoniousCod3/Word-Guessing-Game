#word guessing game

import random
#-------------------------------------------

name=input("What is your name?\n") #user enters name
print(f"Good luck {name}!") #wishes user luck

words = ['rainbow', 'computer', 'science', 'programming',
         'python', 'mathematics', 'player', 'condition',
         'reverse', 'water', 'board', 'geeks'] #word list
word= random.choice(words) #selected random word from words list

print("Guess the characters:\n")
guesses='' #empty string holding all letters guessed by user
turns=12 #num of attempts the user has to guess the word

while turns>0: #game runs as long as user has remaining turns
    failed=0 #counter for num of characters that have not been correctly guessed
    for char in word: #iterates thru each letter in word
        if char in guesses: #if char has been guessed and in guesses, display it
            print(char, end=" ")
        else: #if char has not been guessed, an underscore is displayed & failed is incremented by 1
            print("_")
            failed+=1

    if failed==0: #means all chars in word have been guessed
        print("You win!")
        print(f"The word is: {word}") #correct word displayed
        break #breaks while loop, ending the game

    guess = input("Guess a letter:\n")
    guesses+=guess #guessed character added to guesses string

    if guess not in word: #if guessed letter not in the word, decreases turns
        turns-=1
        print(f"Wrong! You have {turns} more guesses!")
    
    if turns==0:
        print("You lose!")
        break