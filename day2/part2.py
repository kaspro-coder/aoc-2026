from collections import Counter

f = open('input.txt', 'r')
content = f.read()
c = content.strip()
colors = "roygbv"
current_pos = 0
total_distance = 0

for _ in range(len(c)):
    for dist in range(6, 0, -1):
        target_pos = (current_pos + dist) % 6
        target_color = colors[target_pos]
        counts = Counter(c)
        if counts[target_color] > 0:
            total_distance += dist
            counts[target_color] -= 1
            current_pos = target_pos
            break 

print(total_distance)