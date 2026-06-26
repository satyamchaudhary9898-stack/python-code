'''
2. Multiplication Table Generator
function बनाउनुहोस् जसले number लिन्छ।
loop प्रयोग गरेर 1 देखि 10 सम्म multiplication table print गर्नुहोस्।
if-else प्रयोग गरेर result even वा odd हो भनेर देखाउनुहोस्।
'''
def multiplication_table():
    for i in range(1,11):
        for j in range(1,11):
            mul=i*j
            if mul % 2 == 0:
                print(i,"*",j,"=",mul,"Even")
            else:
                print(i,"*",j,"=",mul,"Odd")
multiplication_table()
