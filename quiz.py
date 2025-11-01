print("Welcome to the Quiz")
score = 0
answer = input("1.Which is the largest country")
if answer == "Russia" or answer == "russia" or answer =="RUSSIA":
    print("Its an correct answer")
    score = score+1
    #score+=1
else:
    print("Its incorrect")

answer = input("2.Which is the smallest country")
if answer.lower()== "vatican city":
    print("Its an correct answer")
    score = score+1
    #score+=1
else:
    print("Its incorrect")

answer = input("3.Percentage of people who likes BMW")
if answer == "92%":
    print("Its an correct answer")
    score = score+1
    #score+=1
else:
    print("Its incorrect")

print("4.what is most played game?\n a.roblox \n b.minecraft \n c.freefire \n d.parents brain")
answer = input()
if answer.lower()== "a" or answer.lower()== "roblox":
    print("Its an correct answer")
    score = score+1
    #score+=1
else:
    print("Its incorrect")


answer = int(input("5. 10*10/10*10*0"))
if answer == 0:
    print("Its an correct answer")
    score = score+1
    #score+=1
else:
    print("Its incorrect")

print("The final score is ", score ,"/5")