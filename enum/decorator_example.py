import time
def add_logging(function):
    def wrapper():
        print("starting function")
        function()
        print("function completed")

def add_time(function):
    def wrapper():
        start=time.time()
        print(start)
        function()

        end=time.time()
        print("time is ",end-start)
    return wrapper


@add_time
def greet():
    print("hello")

greet()



