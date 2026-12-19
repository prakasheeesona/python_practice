class InsufficientBalanceError(Exception):
    pass

balance=1500
amount=800
try:
    if amount>balance:
        raise InsufficientBalanceError("Insufficient Balance")

except InsufficientBalanceError as error:
    print("insuffient error")

finally:
    print("processing done")