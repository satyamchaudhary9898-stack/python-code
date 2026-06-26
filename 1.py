'''
1. Even or Odd Checker
एउटा function बनाउनुहोस् जसले एक number लिन्छ।
if-else प्रयोग गरेर even वा odd छ भनेर check गर्नुहोस्।
loop प्रयोग गरेर 1 देखि 10 सम्मका सबै numbers check गर्नुहोस्।
'''
def even_odd(num):
    if num % 2== 0:
        print(num,"is even")
    else:
        print(num,"is odd")
for i in range(1,1000):
    even_odd(i)
    