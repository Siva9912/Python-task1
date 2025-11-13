
def add(num1,num2):
    return (num1+num2)

def sub(num1,num2):
    return (num1-num2)

def multiply(num1,num2):
    return (num1*num2)

def divide(num1,num2):
    if num2==0:
        print ("Cannot Divide by Zero")
    return (num1/num2)

while True:
    print("\n--- Simple Calculator ---")
    choice = input("Choose (+, -, *, /) or type 'exit' to quit: ")

    if choice == "exit":
        print("Exiting calculator...")
        break

    num1=float(input("Enter First Number :"))
    num2=float(input("Enter Second Number :"))
    if choice=="+":
        print("Result :" ,add(num1,num2))
    elif choice == "-":
        print("Result :" ,sub(num1,num2))
    elif choice == "*":
        print("Result :" ,multiply(num1,num2))
    else:
        print("Result :" ,divide(num1,num2))
    print("Invalid !! Try Again")