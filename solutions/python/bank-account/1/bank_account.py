"""
notes:

Your task is to implement bank accounts supporting 
opening
closing, 
withdrawals,
deposits of money.

# This is not tested right? since it requires multi-threading and concurrency 
As bank accounts can be accessed in many different ways (internet, mobile phones, automatic charges), your bank software must allow accounts to be safely accessed from multiple threads/processes (terminology depends on your programming language) in parallel.
For example, there may be many deposits and withdrawals occurring in parallel; you need to ensure there are no [race conditions][wikipedia] between when you read the account balance and set the new balance.

It should be possible to close an account; operations against a closed account must fail.

errors to handle!!
# account is not open
raise ValueError('account not open')

# account is already open
raise ValueError('account already open')

# incorrect withdrawal/deposit amount
raise ValueError('amount must be greater than 0')

# withdrawal is too big
raise ValueError('amount must be less than balance')



Bank Account
1. states
OPEN
CLOSED


2. behaviors
get_balance
- valid when : state == OPEN
- effect on state : NA
- returns: balance
- errors: raise RuntimeError() if accoutn is closed
open
- valid when: state == CLOSED
- effect on state: -> OPEN
- returns: bool
- errors: ValueError('account already open')
deposit
- valid when: state == OPEN
- effect on state: NA
- returns: bool if deposits successfully
- errors: ValueError when amount is not greater than 0
RuntimeError when state is closed 
withdraw
- valid when: state == OPEN
- effect on state: NA
- returns: bool if withdraw is successful
- errors: ValueError when amount is not gtreater than 0
Runtimeerror when state is closed
ValueError - take out more moeny than you have, balance goes below 0
close
- valid when: state == OPEN
- effect on state: -> CLOSED
- returns: bool
- errors: ValueError(accout is already closed)

"""

from enum import Enum, auto


class State(Enum):
    OPEN = auto()
    CLOSED = auto()


class BankAccount:
    def __init__(self):
        self.state = State.CLOSED
        self.balance = 0

    def get_balance(self):
        """
        get_balance
        - valid when : state == OPEN
        - effect on state : NA
        - returns: balance
        - errors: raise ValueError() if accoutn is closed
        """
        if self.state != State.OPEN:
            raise ValueError("account not open")
        
        return self.balance

    def open(self):
        """
        open
        - valid when: state == CLOSED
        - effect on state: -> OPEN
        - returns: na
        - errors: ValueError('account already open')
        """
        if self.state != State.CLOSED:
            raise ValueError("account already open")

        self.balance = 0
        self.state = State.OPEN
        
        return

    def deposit(self, amount):
        """
        deposit
        - valid when: state == OPEN
        - effect on state: NA
        - returns: na
        - errors: ValueError when amount is not greater than 0
        ValueError when state is closed 
        """
        if amount <= 0:
            raise ValueError('amount must be greater than 0')
        if self.state != State.OPEN:
            raise ValueError('account not open')

        self.balance += amount
       
        return


    def withdraw(self, amount):
        """
        withdraw
        - valid when: state == OPEN
        - effect on state: NA
        - returns: bool if withdraw is successful
        - errors: ValueError when amount is not gtreater than 0
        ValueError when state is closed
        ValueError - take out more moeny than you have, balance goes below 0
        """
        if self.state != State.OPEN:
            raise ValueError('account not open')
        if amount <= 0:
            raise ValueError('amount must be greater than 0')
        if amount > self.balance:
            raise ValueError('amount must be less than balance')

        self.balance -= amount
        
        return


    def close(self):
        """
        close
        - valid when: state == OPEN
        - effect on state: -> CLOSED
        - returns: na
        - errors: ValueError(accout is already closed)
        """
        if self.state != State.OPEN:
            raise ValueError('account not open')

        self.state = State.CLOSED
        self.balance = 0

        return
