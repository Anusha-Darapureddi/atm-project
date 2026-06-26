class Bank:
    def __init__(self,pin=2212,balance=10000,transaction_history=None,attempts=3):
        self.pin=pin
        self.balance=balance
        self.attempts=attempts
        
        if (transaction_history==None):
            self.transaction_history=[]
        else:
            self.transaction_history=transaction_history
            
    def pin_(self):
        while self.attempts>0:
           
            pin_input=int(input("enter four digit pin"))
            if(len(str(pin_input))==4):
                if(pin_input==self.pin):
                    print("you are in")
                    return True
                    
                else:
                    print("please enter correct pin")
                    
                    self.attempts-=1  
                    if self.attempts>0:
                        print(f"you have still {self.attempts} left")
                    else:
                        print("you are out of your attempts,please contact your nearby bank")
                        break
                        
                
                    
            else:
                print("please enter four digit pin")
    def withdraw(self):
        
        withdraw_input=int(input("enter amount to be withdraw"))
        if(1000<withdraw_input<10000 and withdraw_input%100==0):
            self.balance-=withdraw_input
            print("Thank you for withdrawing amount")
            self.transaction_history.append({"withdraw":withdraw_input})
        else:   
            print("please enter valid amount")
            
    def deposit(self):
        deposit_input=int(input("enter amount to be deposit"))
        if(deposit_input>500 and deposit_input%100==0):
            self.balance+=deposit_input
            print("Thank you for depositing amount")
            self.transaction_history.append({"deposit":deposit_input})
            
    def check_balance(self):
        print(f"your current balance is {self.balance}")
        
    
    def check_transaction_history(self):
        print(self.transaction_history)
        
    def input(self):
        
        while True:
            con_or_exit=input("If you want to continue,press 'c' or if you want to exit then click 'e'").lower()
            if(con_or_exit=="c"):
                
                choice_=int(input("\n 1.withdraw: \n 2.deposit: \n 3.balance_check: \n 4.transaction history:"))
                if(choice_==1):
                    self.withdraw()
                elif(choice_==2):
                    self.deposit()
                elif(choice_==3):
                    self.check_balance()
                elif(choice_==4):
                    self.check_transaction_history()
                else:
                    print("please select option from given")
            
            elif(con_or_exit=="e"):
                print("Thank you visit our bank again")
                break
            else:
                print("please enter only c or e")
        
bank=Bank()
if bank.pin_():
    bank.input()
