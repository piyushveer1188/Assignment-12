def Addition(A,B):
    Result = 0
    Result = A + B
    return Result

def Subtraction(A,B):
    Result = 0
    Result = A - B
    return Result

def Multiplication(A,B):
    Result = 0
    Result = A * B
    return Result

def Division(A,B):
    Result = 0
    Result = A / B
    return Result

def main():
    Value1 = int(input("Enter the first number :"))
    Value2 = int(input("Enter the seconde number :"))

    Ans = Addition(Value1,Value2)
    print("Addition is :",Ans)

    Ans = Subtraction(Value1,Value2)
    print("Subtraction is :",Ans)

    Ans = Multiplication(Value1,Value2)
    print("Multiplication is :",Ans)

    Ans = Division(Value1,Value2)
    print("Division is :",Ans)

if __name__ == "__main__":
    main()
    