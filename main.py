from random import randint

n = randint(1,100)
a = -1
guesses = 0

while(a != n) :
    guesses += 1
    a = int(input("Guess the number : "))
    if(a>n):
        print("Lower number please")
    elif(a<n):
        print("Greater number please")

print(f"Wooo! You have guessed the right number {n} in just {guesses} guesses")
