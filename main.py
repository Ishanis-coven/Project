import random
'''
snake =1
water =2
gun=3

'''

computer =random.choice([1,2,3])
youstr= input("Enter your choice(S/W/G):").strip().upper()
youDict={"S": 1, "W": 2,"G":3} 

reverseDict ={1:"Snake", 2:"Water", 3:"Gun"}

you= youDict[youstr]
if (computer==you):
    print("Its a Draw")
else:
    if(computer==1 and you==3):
        print("You Win")
    elif(computer==1 and you==2):
        print("You Lose")
    elif(computer==2 and you==1):
            print("You Win")
    elif(computer==2 and you==3):
            print("You Lose")
    elif(computer==3 and you==1):
            print("You Lose")
    elif(computer==3 and you==2):
            print("You Win")