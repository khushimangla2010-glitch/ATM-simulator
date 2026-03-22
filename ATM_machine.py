import datetime

print('Welcome to ATM Machine')

password = 5640
balance = 25000
transactions = []
attempt = 0
max_attempts = 3

while attempt < max_attempts:
    pin = int(input('\nEnter your 4-digit pin: '))

    if pin == password:
        print('\nAccess Granted')
        
        while True:
            print('\nSelect an option to perform:')
            print('1. Check balance')
            print('2. Deposit money')
            print('3. Withdraw money')
            print('4. Exit')

            choice = int(input('Enter number (1/2/3/4): '))

            if choice == 1:
                print(f'Current balance: Rs {balance}')

            elif choice == 2:
                deposit = int(input('Enter amount to deposit: Rs '))
                balance += deposit
                time = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')
                transactions.append((time, f'Deposited: Rs {deposit}'))
                print(f'Deposit successful!! \nNew balance: Rs {balance}\n{time}')

            elif choice == 3:
                withdraw = int(input('Enter the amount to withdraw: Rs '))
                if withdraw <= balance:
                    balance -= withdraw
                    time = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')
                    transactions.append((time, f'Withdrawn: Rs {withdraw}'))
                    print(f'Withdrawn successfully!! \nRemaining balance: Rs {balance}\n{time}')
                else:
                    print('Insufficient funds!')

            elif choice == 4:
                print('Thank You for using the ATM Machine! Please visit again.')
                exit() # Exits the entire program

            else:
                print('Invalid input')
        
    else:
        attempt += 1
        remaining = max_attempts - attempt
        print(f'Incorrect PIN! Attempts left: {remaining}')
        if remaining == 0:
            print('Account blocked! Please try again later.')