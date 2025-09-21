Balance=0

valid_pin=True
while(valid_pin):
    valid_pin=False
    pin = input("Enter your 4 digit PIN: ")
    pin_lst = []
    if pin not in pin_lst:
        pin_lst.append(pin)
    print(pin)
    if not pin.isdigit() or len(pin)!=4:
        print("Invalid PIN Number! It should be exactly 4 digits and contain only numbers.")
        valid_pin=True
    else:
        print("Login Successful!")


menu=["Balance Inquiry","Cash Withdrawal","Deposit Money","Change PIN","Exit"]
print("*"*100)

while(True):

    print("\nMenu Options: ")
    for index, i in enumerate(menu, start=1):
        print(index,"-",i)
    choice=int(input("Enter your choice: "))
    if choice <=0 or choice >5:
        print("Please enter a valid number (1-5).")
    else:
        match choice:
            case 1:
                print("Your Balance:",Balance)
            case 2:
                cash_to_withdraw=int(input("Enter the amount to withdraw:"))
                if cash_to_withdraw > Balance:
                    print("Your current Balance is",Balance)
                elif Balance == 0:
                    print("Your Bank Balance is 0")
                elif not cash_to_withdraw <=500 or cash_to_withdraw >=10000 or cash_to_withdraw > Balance:
                    print("Please enter an amount which is minimum amount to withdraw is 500 and maximum amount is 10,000")
                    cash_to_withdraw=int(input("Enter the amount to withdraw:"))
                else:
                    print("Cash withdrawed successfully!")
                    Balance-=cash_to_withdraw
                    print("New Balance :",Balance)
            case 3:
                cash_to_deposit=int(input("Enter the amount to be deposit:"))
                while cash_to_deposit <= 500 or cash_to_deposit > 50000 :
                    print("Please enter an amount which is minimum amount to deposit is 500 and maximum amount is 50,000")
                    cash_to_deposit = int(input("Enter the amount to be deposit:"))
                else:
                    print("Cash deposited Successfully!")
                    Balance+=cash_to_deposit
                    print("New Balance :",Balance)
            case 4:
                old_pin=input("Enter your old PIN Number: ")
                new_pin=input("Enter New PIN Number:")
                Re_pin=input("Re-enter your New PIN Number:")
                while not new_pin.isdigit() or len(new_pin) !=4 or new_pin == old_pin or new_pin != Re_pin:
                    print("PIN must be 4 digits and different from old PIN.")
                    old_pin = input("Enter your old PIN Number: ")
                    new_pin = input("Enter 4 digit New PIN Number:")
                    Re_pin = input("Re-enter your New PIN Number:")
                else:
                    pin=new_pin
                    print("Your New PIN Number is set")
            case 5:
                print("Thank you for using the ATM. Goodbye!")
                break
            case _: #Default case
                print("Invalid option. Please try again.")


