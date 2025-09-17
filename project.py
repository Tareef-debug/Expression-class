class employee:
    input("enter a sum")
    #initializing constructer
    def __init__(self):
        print("sum created ")
    def __del__(self):
        print("destructer called employee created")
obj = employee()
del obj