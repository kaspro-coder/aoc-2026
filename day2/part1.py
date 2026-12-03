f = open('input.txt', 'r')
content = f.read()
c = content.strip()
colors = "roygbv"
current_pos = 0
total_distance = 0

for instruction in c:
    target_pos = colors.index(instruction)
    distance = (target_pos - current_pos) % 6 + 1
    current_pos = target_pos
    total_distance += distance

print(total_distance)
f.close()