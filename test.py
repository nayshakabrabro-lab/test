import random
number=random.randint(1,50)
lives=5
while lives>0:
    guess=int(input("enter a number:"))
    if guess==number:
        print("you won")
        break
    elif abs(number-guess)<=5:
        print("hot")
    elif abs(number-guess)<=10:
        print("warm")
    else:
        print("cold")
    lives=lives-1
    print("lives left:"," "*lives)
    if lives==0:
        print("gameover")
        print("the number was",number)

