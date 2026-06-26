def program(num):
    if num < 0:
        print("Invalid number")
    else:
        result=0
        for i in range(1,num+1):
            result += i
        print("Result:", result)

n=int(input("Enter number: "))
program(n)