#Monthly budget calculator
bud=int(input("Enter your monthly budget :"))
entry=True
food=0
travel=0
Edu=0
oth=0
print("Enter the type of Expense\n1 Food Expense\n2 Travel Expense\n3 Education Expense\n4 Other Expense \n5 Stop entering the expenses")
while entry==True:
    n=int(input("Enter Your Choice"))
    if(n==1):
        a=int(input("Enter your Food Expense"))
        food+=a
    elif n==2:
        a=int(input("Enter your Travel Expense"))
        travel+=a
    elif n==3:
        a=int(input("Enter your Education Expense"))
        Edu+=a
    elif n==4:
         a=int(input("Enter your Other Expense"))
         oth+=a
    elif n==5:
        entry=False
    else:
        print("Invalid Input \nPlease try again")
tot=food+travel+Edu+oth
print(f"Your Total expenses are :\n1 Food Expense : {food}\n2 Travel Expense : {travel}\n3 Education Expense : {Edu}\n4 Other Expense : {oth}\n")
print("Your overall Total expense :",tot)
amtl=bud-tot
if amtl>0:
    print("Amount left :",amtl)
else:
    print("Warning! You have used more than your budget\nYour amount is",amtl)


    
