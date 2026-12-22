print('2026 - Day 2')

with open('./2026/Day2/input.txt') as file:
    lines = [line.rstrip() for line in file]

for line in lines:
    print(line)

def go(start,target):
    points = 'roygbv'
    pos = points.index(start)
    g = points.index(target)
    if start == target:
        return 6
    if g>pos:
        return g-pos
    else:
        return g-pos+len(points)
    assert False

d1 = 0
start='r'
for target in line:
    d1+=go(start,target)
    start = target

start = 'r'
d2 = 0
sortedline = list(line)
while len(sortedline)>0:
    sortedline.sort(key = lambda x: go(start,x))
    target = sortedline.pop()
    d2 += go(start, target)
    start = target

print('------------------------')
print('Part 1:',d1)
print('------------------------')
print('Part 2:',d2)
print('------------------------')