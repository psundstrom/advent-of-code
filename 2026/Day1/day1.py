print('2026 - Day 1')
import math

with open('./2026/Day1/input.txt') as file:
    things = [line.rstrip() for line in file]

for line in things:
    #line = int(line)
    print(line)

uniquethings = list(set(things))

uniquethings.sort(key = lambda x: things.count(x), reverse=True)

print('------------------------')
print('Part 1:',math.prod([int(i) for i in uniquethings[:3]]))
print('------------------------')
print('Part 2:',math.prod([int(i) for i in uniquethings[-3:]]))
print('------------------------')