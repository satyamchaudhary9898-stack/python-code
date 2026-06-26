'''3. Factorial Calculator
एउटा function लेख्नुहोस् जसले number लिन्छ।
loop प्रयोग गरेर factorial calculate गर्नुहोस्।
if-else प्रयोग गरेर negative number भए error message देखाउनुहोस्। '''
def factorial(num):
    if num < 0:
        print("Error: Factorial is not defined for negative numbers.")
    elif num == 0 or num == 1:
        print(f"The factorial of {num} is 1.")
    else:
        result = 1
        for i in range(2, num + 1):
            result *= i
        print(f"The factorial of {num} is {result}.")
number = int(input("Enter a number: "))
factorial(number)
