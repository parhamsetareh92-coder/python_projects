import random
your_point = 0
computer_point = 0
ghanoon = True
while(ghanoon):
    bazi = ['left','right']
    rand = random.randint(0,1)
    a = bazi[rand]
    computer = a
    your_choise = input("left or right? ")
    print("gool was in:",computer,"hand")
    if your_choise == computer:
        your_point = your_point+1
    if your_choise == "left" and computer == "right" or your_choise == "right" and computer == "left":
        computer_point = computer_point + 1
    print("your point is:",your_point)
    print("computer point is:",computer_point)
    if your_point - computer_point == 3 or computer_point - your_point == 3:
        ghanoon = False

if your_point - computer_point == 3:
    print('you won (:')
if computer_point - your_point == 3:
    print("you lost ):")
ap = input("do you want to play again?")
if ap == 'yes':
    your_point = 0
computer_point = 0
ghanoon = True
while(ghanoon):
    bazi = ['left','right']
    rand = random.randint(0,1)
    a = bazi[rand]
    computer = a
    your_choise = input("left or right? ")
    print("gool was in:",computer,"hand")
    if your_choise == computer:
        your_point = your_point+1
    if your_choise == "left" and computer == "right" or your_choise == "right" and computer == "left":
        computer_point = computer_point + 1
    print("your point is:",your_point)
    print("computer point is:",computer_point)
    if your_point - computer_point == 3 or computer_point - your_point == 3:
        ghanoon = False

if your_point - computer_point == 3:
    print('you won (:')
if computer_point - your_point == 3:
    print("you lost ):")
if ap == "no":
    print("have a nice day")
    