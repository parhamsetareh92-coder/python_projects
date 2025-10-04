import random
your_point=0
computer_point=0
shart_bazi=True

while(shart_bazi):
    bazi = ['rock','paper','sisuors']
    rand=random.randint(0,2)
    a = bazi[rand]
    computer=a
    you = input("wich one? (rock,paper,sisuors): ")
    print('computer choise is: ',computer )
    if you == computer:
           print ('equale')
    if you == 'rock' and computer == 'sisuors':
          your_point = your_point+1
    if you == 'rock' and computer == 'paper':
         computer_point = computer_point+1
    if you == 'paper' and computer == 'sisuors':
          computer_point = computer_point+1
    if you == 'paper' and computer == 'rock':
        your_point = your_point+1
    if you == 'sisuors' and computer == 'paper':
        your_point = your_point+1     
    if you == 'sisuors' and computer == 'rock':
        computer_point = computer_point+1
    print('your point is ',your_point)
    print('computer point is ' ,computer_point)
    if your_point-computer_point>=3 or computer_point-your_point>=3:
        shart_bazi=False
if your_point > computer_point:
    print('you won')
elif your_point < computer_point:
    print('you lost')
ap = input('the game finished do you want to play again?')
if ap == 'yes':
    your_point=0
computer_point=0
shart_bazi=True

while(shart_bazi):
    bazi = ['rock','paper','sisuors']
    rand=random.randint(0,2)
    a = bazi[rand]
    computer=a
    you = input("wich one? (rock,paper,sisuors): ")
    print('computer choise is: ',computer )
    if you == computer:
           print ('equale')
    if you == 'rock' and computer == 'sisuors':
          your_point = your_point+1
    if you == 'rock' and computer == 'paper':
         computer_point = computer_point+1
    if you == 'paper' and computer == 'sisuors':
          computer_point = computer_point+1
    if you == 'paper' and computer == 'rock':
        your_point = your_point+1
    if you == 'sisuors' and computer == 'paper':
        your_point = your_point+1     
    if you == 'sisuors' and computer == 'rock':
        computer_point = computer_point+1
    print('your point is ',your_point)
    print('computer point is ' ,computer_point)
    if your_point-computer_point>=3 or computer_point-your_point>=3:
        shart_bazi=False
if your_point > computer_point:
    print('you won')
elif your_point < computer_point:
    print('you lost')
if ap == "no":
    print("the game finishted")