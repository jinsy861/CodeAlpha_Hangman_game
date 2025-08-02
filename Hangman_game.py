import random
words=("apple","orange","banana","graps","pineapple")
secret_word=random.choice(words)
guess_word=[]
guess_attempts=6

print("Hello! start our Hangman_game")
print("you can guess only one alphaletter at one time")
print("_"*len(secret_word))

while guess_attempts>0:
    guess=input("enter the guess alphaletter:").lower()
    if not guess.isalpha() or len(guess)!=1:
        print("please enter a single alphabetic character.")
    if guess in guess_word:
        print("you already guessed that lettter.")
        continue
    guess_word.append(guess)
    if guess in secret_word:
        print("✅ Good guess!")
    else:
        guess_attempts -= 1
        print(f"❌ Wrong guess! Attempts left: {guess_attempts}")


    display_word=""
    for letter in secret_word:
        if letter in guess_word:
            display_word += letter + ""
        else:
            display_word +="_"
    print("\nWord: " + display_word.strip())

    if all(letter in guess_word for letter in secret_word):
        print("\n🎉 Congratulations! You've guessed the word!")
        break
else:
    print(f"\n💀 Game over! The word was: {secret_word}")