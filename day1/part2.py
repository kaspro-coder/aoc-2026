from collections import Counter

f = open('input.txt', 'r')
content = f.read()
lines = content.split('\n')
lines = [line for line in lines if line]  # Remove empty lines
liste = [int(line) for line in lines]
counts = Counter(liste)
least_common_3 = sorted(counts.items(), key=lambda item: item[1])[:3]
print(least_common_3)
f.close()