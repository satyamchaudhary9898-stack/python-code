'''2. Palindrome Number Range Checker
Function takes two numbers (start, end)
Loop through range
If-else to check palindrome
Count how many palindromes exist'''

start = int(input("Enter start number: "))
end = int(input("Enter end number: "))
count=0
for i in range(start,end+1):
    num=i
    original = i
    original= num
    reversed_num= 0
    while num >0:
        digit = num % 10
        reversed_num= reversed_num*10+digit
        num = num //10
        if original == reversed_num:
            print(original,"is palindrome")
        else:
            print(original,"is not a palindrome")
print(count,"palindromes exist")
