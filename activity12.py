roman = {'I':1,'V':5,'X':10,'L':50,'C':100}
s = input("Enter Roman numeral: ")

total = 0
for i in range(len(s)):
    if i+1 < len(s) and roman[s[i]] < roman[s[i+1]]:
        total -= roman[s[i]]
    else:
        total += roman[s[i]]

print("Integer value:", total)
