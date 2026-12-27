try:
    age=int("abc")
except (ValueError,TypeError):
    print("please enter valid number")
except ZeroDivisionError:
    print("please enter number other than 0")
else:
    print("conversion successful")
finally:
    print("finally used")

    
