exp_track = []
import datetime 

def add_exp(expenses):
    
    try : 
        amt = int(input("\nEnter the Amount : "))     
        desc = input("Enter the Description : ")
    
        if amt and desc :
            desc.upper()
            expenses.append({"Amount" : amt , "Desc" : desc})
            print("\nExpense added sucessfully!!\n")
        else :
            print("Expense cannot be empty!!") 
    
    except ValueError : 
    
        print("Only Numbers are acceptable in amount section")



def view_exp(expenses) :
    for i, exp in enumerate(expenses,start=1) :
        print("{}. {} - ₹{}\n".format(i,exp["Desc"], exp["Amount"])) 
    




def total_exp(expenses):
    t_date = datetime.date.today()   
    
    total = 0
    
    if  expenses :
        total = sum(exp["Amount"] for exp in expenses)
        
        print("\nYour total Expense of {} : ₹{}\n".format(t_date, total))  
    else : 
        print("Expanse can not be empty in order to check total expense !!\n") 

     
    
    
    
def remove_exp(expenses) :
    
    view_exp(exp_track) 
    
    if  expenses :
    
        rmv = int(input("Enter the Expense you want to remove(Ex :- 1) : "))
        for i , itr in enumerate(expenses,start=1) :
            clock = False
            if rmv == i  :  
                clock = True  
                expenses.pop(i-1)  
                print("\nExpense removed sucessfully\n")
            else :
                clock = False 
        if clock == False :
            print("Invalid input Expense does not exist!!]n") 
                
    else : 
        print("Expense list is already empty !!\n")
    
    
    
while True :
    print("1. Add Expense")
    print("2. View Expense")
    print("3. Total Amount")
    print("4. Remove Expense")
    print("q. To quite \n")
    
    opt = input("Enter your choice : ")
    
    if opt.lower() == "q" :
        break
    elif opt == "1" :
        add_exp(exp_track) 
    elif opt == "2" :
        view_exp(exp_track) 
    elif opt == "3" :
        total_exp(exp_track) 
    elif opt == "4" :
        remove_exp(exp_track)
        
    else :
        print("Invalid Input !!!")  
    
    
    
    