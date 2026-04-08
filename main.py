import random
import string   
import json
from pathlib import Path



class BankAccount:
    data=[]
    database='data.json'

    try:
        if Path(database).exists():
            with open(database,'r') as file:
                data=json.loads(file.read())
        else:
            print("No such file exists.")

    except Exception as e :
        print("Error:",e)


    @staticmethod
    def update_data(self):
        with open(BankAccount.database,'w') as file:
            file.write(json.dumps(BankAccount.data))

    @classmethod
    def accountgenerate(cls):
        alpha=random.choices(string.ascii_uppercase,k=3)
        num=random.choices(string.digits,k=4)
        spechar=random.choices("!@#$%^&*",k=2)

        id=alpha+num+spechar
        random.shuffle(id)
        return ''.join(id)
    

        
    def create_account(self):
        info={"Name":input("Enter your name: "),
              "Age":int(input("Enter your age: ")),  
              "Email":input("Enter your email: "),
              "Pin":input("Enter your 4 digit pin: "),
              "AccountNo": BankAccount.accountgenerate(),
              "Balance":0}
        
        if info['Age'] < 18 or len(str(info['Pin'])) != 4:
            print("You are not eligible to create an account.")
        
        else:
            print("Account created successfully!")

        for i in info:
            print(f"{i}: {info[i]}")

        print("Please note down your account number for future reference.")

        BankAccount.data.append(info)
        BankAccount.update_data(self)
        

    def deposit_money(self):
        account_number=input("Enter your account number: ")
        pin=input("Enter your 4 digit pin: ")
        
        userdata= [i for i in BankAccount.data if i['AccountNo']==account_number and i['Pin']==pin]

        if not userdata:
            print("no such account found.")

        else:
            amount=int(input("Enter the amount to deposit: "))
            userdata[0]['Balance']+=amount
            print(f"Amount deposited successfully! Your balance is: {userdata[0]['Balance']}")
            BankAccount.update_data(self)

    def withdraw_money(self):
        account_number=input("Enter your account number: ")
        pin=input("Enter your 4 digit pin: ")
        
        userdata= [i for i in BankAccount.data if i['AccountNo']==account_number and i['Pin']==pin]

        if userdata == False:
            print("no such account found.")

        else:
            amount=int(input("Enter the amount to withdraw: "))
            if amount > userdata[0]['Balance']:
                print("Insufficient balance.")
            else:
                userdata[0]['Balance']-=amount
                print(f"Amount withdrawn successfully! Your balance is: {userdata[0]['Balance']}")
                BankAccount.update_data(self)


    def details(self):
        account_number=input("Enter your account number: ")
        pin=input("Enter your 4 digit pin: ")
        
        userdata= [i for i in BankAccount.data if i['AccountNo']==account_number and i['Pin']==pin]

        if userdata == False:
            print("no such account found.")

        else:
            for i in userdata[0]:
                print(f"{i}: {userdata[0][i]}")     

    def update_details(self):
        account_number=input("Enter your account number: ")
        pin=input("Enter your 4 digit pin: ")
        
        userdata= [i for i in BankAccount.data if i['AccountNo']==account_number and i['Pin']==pin]

        if userdata == False:
            print("no such account found.")

        else:
            print("Press 1 to update Name")
            print("Press 2 to update Age")
            print("Press 3 to update Email")

            c = int(input("Enter your choice: "))

            if c == 1:
                new_name=input("Enter your new name: ")
                userdata[0]['Name']=new_name
                print("Name updated successfully!")
                BankAccount.update_data()

            elif c == 2:
                new_age=int(input("Enter your new age: "))
                userdata[0]['Age']=new_age
                print("Age updated successfully!")
                BankAccount.update_data()

            elif c == 3:    
                new_email=input("Enter your new email: ")
                userdata[0]['Email']=new_email
                print("Email updated successfully!")
                BankAccount.update_data(self)

    def delete_account(self):
        account_number=input("Enter your account number: ")
        pin=input("Enter your 4 digit pin: ")
        
        userdata= [i for i in BankAccount.data if i['AccountNo']==account_number and i['Pin']==pin]

        if userdata == False:
            print("no such account found.")

        else:
            BankAccount.data.remove(userdata[0])
            print("Account deleted successfully!")
            BankAccount.update_data(self)



user = BankAccount()


print("Welcome to the Bank Management System")
print("1. Create Account")
print("2. Deposit Money")
print("3. Withdraw Money")
print("4. View Account Details")
print("5. Update Account Details")
print("6. Delete Account")

choice = int(input("Enter your choice: "))



if choice == 1:
    user.create_account()

elif choice == 2:
    user.deposit_money()

elif choice == 3:
    user.withdraw_money()

elif choice == 4:
    user.details()

elif choice == 5:
    user.update_details()

elif choice == 6:
    user.delete_account()   

else:
    print("Invalid choice.")
