def show_balance(balance):
    print(f"your balance is${balance:2f}")
    def deposit():
        amount=float(input("enter an amount to be deposited"))
        if amount<0:
            print("That's not a valid amount")
        else:
            return amount
        def withdraw(balance):
            amount=float(input("enter amount to be withdraw:"))
            if amount>balance:
                print("insufficient funds")
            elif amount<0:
                print("amount must be greater than 0")
            else:
                return amount
            def main():
                balance=0
                is_running=True
                print("banking program")
                print("1.show balance")
                print("2.deposit")
                print("3.withdraw")
                print("4.exit")
                choice=input("enter your choice(1-4):")
                if choice=='1':
                    show_balance(balance)
                elif choice=='2':
                    balance+=deposit()
                elif choice=='3':
                    balance-=withdraw(balance)
                elif choice=='4':
                    is_running=False
                else:
                    print("That is not a valid choice")
                    print("Thank you! have a nice day!")
                        
                main()