low = 1                             # Smallest possible number
high = 100                          # Largest possible number
attempts = 0                        # Count guesses
 
print("Think of a number between 1 and 100.")
print("I will try to guess it!")
while low <= high:
    guess = (low + high) // 2        # Guess the middle number
    attempts += 1
    print("My guess is:", guess)
    feedback = input("Higher, Lower or Correct? ").lower().strip()
    if feedback == "higher":
        low = guess + 1              # Remove guess and smaller numbers
    elif feedback == "lower":
        high = guess - 1             # Remove guess and larger numbers
    elif feedback == "correct":
        print("Correct number:", guess)
        print("Total attempts:", attempts)
        break
    else:
        print("Please enter Higher, Lower or Correct.")
        attempts -= 1               # Invalid answer is not a guess
else:
    print("No number left. Please check the feedback.")