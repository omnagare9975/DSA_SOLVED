s = "apple"
frequency = [0] * 26

for char in s:
    frequency[ord(char) - ord('a')] += 1

print(frequency) 
