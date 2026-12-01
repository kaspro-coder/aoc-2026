from collections import Counter

f = open('input.txt', 'r')
content = f.read()
lines = content.split('\n')
lines = [line for line in lines if line]  # Remove empty lines
liste = [int(line) for line in lines]
counts = Counter(liste).most_common(3)
print(counts)
f.close()