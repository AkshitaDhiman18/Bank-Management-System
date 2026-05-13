import json
import random
import string
from pathlib import Path


class Bank:
    #creating/loading a dummy data from json file for updating the changes according to the user
    database= Path("data.json")
    data= []       #Dummy Data
    

    #doing exception handling is any expection appears during the creation of dummy data
    try:
        if Path(database).exists():

            #opening the database file in read mode
            with open(database) as fs:
                data= json.loads(fs.read())
        else:
            print("no such file exists")
            
    except Exception as err:
        print(f"an exception occurred as {err}")
    


    #updation in json file
    @classmethod
    def __update(cls):
        with open(cls.database, 'w') as fs:
            json.dump(cls.data, fs, indent=4)
            
           
           
    #generating acccount number
    @classmethod
    def __accountgenerate(cls):
        alpha = random.choices(string.ascii_letters, k=3)      #alphabets
        num = random.choices(string.digits, k=3)               #numbers
        splchar = random.choices(string.punctuation, k=1)      #specialcharacters

        id= alpha + num + splchar
        random.shuffle(id)
        return "".join(id)


    #account creation
    def CreateAccount(self):
        info={
            "Name": input("Enter Your Full Name :- "),
            "Age": int(input("Enter Your Age :- ")),
            "Email": input("Enter Your Valid Email :- "),
            "Pin": str(input("Enter Your 4-digit PIN :- ")),
            "AccountNo": Bank.__accountgenerate(),
            "Balance": 0
        }
        if info['Age'] < 18 and len(info['Pin']) != 4:
            print("Account creation failed: You must be at least 18 years old and provide a 4-digit PIN.")
        elif info['Age'] < 18:
            print("We regret that applicants under 18 years of age are not eligible to open an account.")
        elif len(info['Pin']) != 4:
            print("Please enter a valid 4-digit PIN to proceed.")
        else:
            print("Account has been created successfully!")
            for i in info:
                print(f"{i} : {info[i]}")
            print("please remember your Account Number") 
        

            #uploading the asked data from user to json file
            Bank.data.append(info)

            Bank.__update()

            
    #money deposition
    def depositmoney(self):
        accnumber = input("Enter Your Account Number :- ")
        pin = str(input("Enter Your Valid PIN :- "))

        userdata = [i for i in Bank.data if i['AccountNo'] == accnumber and i['Pin'] == pin]

        if not userdata:
            print("No account found with the provided details.")
        else:
            amount = float(input("Please enter the amount you want to deposit into your account : "))
            if amount <=0:
                print("Invalid deposit amount. Please enter an amount greater than 0.")
            else:
                userdata[0]['Balance'] += amount
                Bank.__update()
                print(f"{amount} is deposited successfully")


    #money withdrawal
    def withdrawmoney(self):
        accnumber = input('Enter Your Account Number :- ')
        pin = str(input("Enter Your Valid PIN :- "))

        userdata = [i for i in Bank.data if i['AccountNo'] == accnumber and i['Pin'] == pin]

        if not userdata:
            print("No account found with the provided details.")
        else:
            amount = float(input("Please enter the amount you want to withdraw from your account :- "))
            if amount > userdata[0]['Balance']:
                print("Insufficient balance. The requested amount exceeds your available account balance.")
            else:
                userdata[0]['Balance']  -= amount
                Bank.__update()
                print("successfull withdrawal")

    
    #show details
    def showdetails(self):
        accnumber = input('Enter Your Account Number :- ')
        pin = str(input("Enter Your Valid PIN :- "))

        userdata =[i for i in Bank.data if i['AccountNo'] == accnumber and i['Pin'] == pin]
        print("Your Details Are :- \n\n")
        for user_id, user_info in userdata[0].items():
            print(f"{user_id} : {user_info}")
        

    #updating the details
    def updatedetails(self):
        accnumber = input('Enter Your Account Number :- ')
        pin = str(input("Enter Your Valid PIN :- "))

        userdata = [i for i in Bank.data if i['AccountNo'] == accnumber and i['Pin'] == pin]

        if not userdata:
            print("The details entered do not match any existing account. Please review your account number and PIN before proceeding.")
        else:
            print("For security reasons, the account number, age, and account balance cannot be modified.")
            print("\n")
            print("Fill the details for change or leave it empty if don't want to change")

            newdata = {
                "Name" : input("Enter New Name Or Press Enter To Skip :- "),
                "Email" : input("Enter New Valid Email Or Press Enter To Skip :- "),
                "Pin": str(input("Enter Your New 4-digit PIN or Press Enter To Skip :- "))
            }

            if newdata["Name"] == "":
                newdata["Name"] = userdata[0]['Name']

            if newdata["Email"] == "":
                newdata["Email"] = userdata[0]['Email']

            if newdata["Pin"] == "":
                newdata["Pin"] = userdata[0]['Pin']

            newdata["Age"] = userdata[0]['Age']
            newdata["AccountNo"] = userdata[0]['AccountNo']
            newdata["Balance"] = userdata[0]['Balance']

            userdata[0]["Name"] = newdata["Name"]
            userdata[0]["Email"] = newdata["Email"]
            userdata[0]["Pin"] = newdata["Pin"]

            Bank.__update()

            print("Bank Details Successfully Updated.")
            print("THANKYOU!")

    
    #deleting account
    def deleteaccount(self):
        accnumber = input('Enter Your Account Number :- ')
        pin = str(input("Enter Your Valid PIN :- "))

        userdata = [i for i in Bank.data if i['AccountNo'] == accnumber and i['Pin'] == pin]
        
        if not userdata:
            print("The details entered do not match any existing account. Please review your account number and PIN before proceeding.")
        else:
            confirm = input("Enter YES if you actually wants to delete your account or Enter NO to cancel :- ")
             
            if confirm.upper() == "YES":
                Bank.data.remove(userdata[0])
                Bank.__update()
                print("Your Account Has Been Deleted Successfully")
            elif confirm.upper() == "NO":
                print("Account Deletion Has Been Cancelled")
            else:
                print("Invaid Response. Please Enter YES Or NO")
            

user=Bank()

#this is the interaction with the user
print("press 1 for creating an account")
print("press 2 for depositing money in the bank")
print("press 3 for withdrawing the money")
print("press 4 for details")
print("press 5 for updating the details")
print("press 6 for deleting your account")


#taking response from the user
check= int(input("Enter Your Response: "))

if check == 1:             
    user.CreateAccount()

if check == 2:             
    user.depositmoney()

if check == 3:
    user.withdrawmoney()   

if check == 4:             
    user.showdetails()

if check == 5:             
    user.updatedetails()

if check == 6:
    user.deleteaccount()




 