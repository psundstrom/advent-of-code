print('2026 - Day 3')

with open('./2026/Day3/input.txt') as file:
    lines = [line.rstrip() for line in file]

LC = len(lines[0])
LR = len(lines)

for line in lines:
    print(line)

def check(r,c):
    n = 0
    if lines[r][c] == '#':
        for s in range(1,min(LR-r, LC-c)):
            if r + s>=LR or c + s>=LC:
                continue
            if lines[r][c + s] == '#' and lines[r + s][c + s] == '#' and lines[r + s][c] == '#':
                n += 1
    return n

def checkrotated(r,c):
    n = 0
    if lines[r][c] == '#':
        s = LR-r + LC - c
        for d1 in range(0,s):
            for d2 in range(s-d1, 0, -1):
                found=True
                for dr, dc in (d1,d2), (d1+d2, d2-d1), (d2, - d1):
                    if not (0<=r+dr<LR):
                        found=False
                        break
                    if not (0<=c+dc<LC):
                        found=False
                        break
                    if lines[r + dr][c + dc] != '#':
                        found=False
                        break
                if found:
                    n+=1
    return n

n1 = 0
n2 = 0
for row in range(LR):
    for col in range(LC):
        n1 += check(row, col)
        n2 += checkrotated(row, col)

print('------------------------')
print('Part 1:',n1)
print('------------------------')
print('Part 2:',n2)
print('------------------------')