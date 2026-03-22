A simple command-line ATM simulator built in Python that replicates basic banking operations.

1) Features

PIN Authentication with a maximum of 3 attempts before account lockout
Check Balance — view your current account balance
Deposit Money — add funds to your account
Withdraw Money — withdraw funds with insufficient balance protection
Transaction Timestamping — every deposit and withdrawal is recorded with date and time

2) Usage

Run the script and enter the 4-digit PIN when prompted.
Choose an option from the menu:

1 — Check Balance
2 — Deposit Money
3 — Withdraw Money
4 — Exit


Follow the on-screen prompts to complete your transaction.


Default PIN: 5640
Starting Balance: Rs 25,000


3) Sample Output
Welcome to ATM Machine

Enter your 4-digit pin: 5640

Access Granted

Select an option to perform:
1. Check balance
2. Deposit money
3. Withdraw money
4. Exit
Enter number (1/2/3/4): 2

Enter amount to deposit: Rs 5000
Deposit successful!!
New balance: Rs 30000
2026-03-22 10:45:32

4) Future Improvements

 Store account data in a file or database
 Support multiple user accounts
 Add a transaction history view option
 Implement PIN change functionality
 
