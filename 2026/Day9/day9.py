print('2026 - Day 9')

with open('./2026/Day9/input.txt') as file:
    grid = [list(line.rstrip()) for line in file]

for row in grid:
    print(row)

COST={}
COST['|']=2
COST['-']=3
COST['F']=5
COST['7']=7
COST['L']=11
COST['J']=13

print(grid[0])

LR = len(grid)
LC = len(grid[0])

def check(r,c):
    if r<0 or r>=LR:
        return '#'
    if c<0 or c>=LC:
        return '#'
    return grid[r][c]

def isforcing(r,c):
    ct = 0
    d = []
    if check(r,c)=='#':
        return 0, []
    for dr,dc in (1,0),(-1,0),(0,1),(0,-1):
        rr = r+dr
        cc = c+dc
        if not (0<=rr<LR and 0<=cc<LC):
            continue
        if check(rr,cc) == '-' and dc in [1, -1]:
            ct+=1
            d.append((dr,dc))
        if check(rr,cc) == '|' and dr in [1, -1]:
            ct+=1
            d.append((dr,dc))
        if check(rr,cc) in ['7', 'J'] and dc==1:
            ct+=1
            d.append((dr,dc))
        if check(rr,cc) in ['F','L'] and dc==-1:
            d.append((dr,dc))
            ct+=1
        if check(rr,cc) in ['F','7'] and dr==-1:
            ct+=1
            d.append((dr,dc))
        if check(rr,cc) in ['L','J'] and dr==1:
            ct+=1
            d.append((dr,dc))
    if ct==2:
        return True, d

    
    # if check(rr,cc) == '.':
    #     if dr == 1 and 
    #     ct+=1
    #     d.append((dr,dc))


    
    print(ct, d)
    return ct, d

# print(count(0,0))
# print(count(1,0))
# print(count(5,19))


def deduce(r,c):
    if r==0 and c==1:
        pass
    if check(r,c) != '.':
        return [check(r,c)]
    possible = []

    if check(r, c+1) in ['-','7','J'] and check(r,c-1) in ['-','F','L']: # and check(r+1, c) in ['#', '7', 'F', '-'] and check(r-1,c) in ['#', 'L', 'J','-']:
        possible.append('-')
    elif check(r, c+1) in ['.','-','7','J'] and check(r,c-1) in ['.','-','F','L'] and check(r+1, c) in ['#', '7', 'F', '-'] and check(r-1,c) in ['#', 'L', 'J','-']:
        possible.append('-')
    # '|' if dr ±1 are possible, and dc ±1 are not
    if check(r + 1, c) in ['|','J','L'] and check(r - 1,c) in ['|','F','7']: # and check(r, c+1) in ['#', 'L', 'F', '|'] and check(r, c-1) in ['#', 'J', '7', '|']:
        possible.append('|')
    elif check(r + 1, c) in ['.','|','J','L'] and check(r - 1,c) in ['.','|','F','7'] and check(r, c+1) in ['#', 'L', 'F', '|'] and check(r, c-1) in ['#', 'J', '7', '|']:
        possible.append('|')
    # 'F'
    if check(r, c + 1) in ['-','7','J'] and check(r + 1,c) in ['|','L','J']: # and check(r, c-1) in ['#', '7', 'J', '|'] and check(r-1, c) in ['#', 'J', 'L', '-']:
        possible.append('F')
    elif check(r, c + 1) in ['.','-','7','J'] and check(r + 1,c) in ['.','|','L','J'] and check(r, c-1) in ['#', '7', 'J', '|'] and check(r-1, c) in ['#', 'J', 'L', '-']:
        possible.append('F')
    # 'L'
    if check(r, c + 1) in ['-','7','J'] and check(r - 1,c) in ['|','F','7']: # and check(r, c - 1) in ['#','7','J', '-'] and check(r + 1, c) in ['#', '7', 'F', '-']:
        possible.append('L')
    elif check(r, c + 1) in ['.','-','7','J'] and check(r - 1,c) in ['.','|','F','7'] and check(r, c - 1) in ['#','7','J', '|'] and check(r + 1, c) in ['#', '7', 'F', '-']:
        possible.append('L')
    # 'J'
    if check(r, c - 1) in ['-','F','L'] and check(r - 1,c) in ['|','F','7']: # and check(r+1, c) in ['#', '-', '7', 'F'] and check(r, c +1) in ['#', '|', 'F', 'L']:
        possible.append('J')
    elif check(r, c - 1) in ['.','-','F','L'] and check(r - 1,c) in ['.','|','F','7'] and check(r+1, c) in ['#', '-', '7', 'F'] and check(r, c +1) in ['#', '|', 'F', 'L']:
        possible.append('J')
    # '7'
    if check(r, c - 1) in ['-','F','L'] and check(r + 1,c) in ['|','L','J']: # and check(r - 1, c) in ['#', '-', 'L', 'J'] and check(r, c + 1) in ['#', '|', 'F', 'L']:
        possible.append('7')
    elif check(r, c - 1) in ['.','-','F','L'] and check(r + 1,c) in ['.','|','L','J'] and check(r - 1, c) in ['#', '-', 'L', 'J'] and check(r, c + 1) in ['#', '|', 'F', 'L']:
        possible.append('7')
    return possible

replaced = True
while replaced:
    replaced = False
    toreplace=[]
    for r in range(LR):
        for c in range(LC):
            ch = deduce(r,c)
            if len(ch)==1 and ch[0] != grid[r][c]:
                toreplace.append((ch[0],r,c))
                replaced = True
    for ch, r, c in toreplace:
        grid[r][c]=ch

for row in grid:
    print(''.join(row))

cost = 0
for r, row in enumerate(grid):
    for c, col in enumerate(row):
        ch = grid[r][c]
        if ch in COST.keys():
            cost+=COST[ch]*(1 + r + c*1000)

print(cost)


print('------------------------')
print('Part 1:',0)
print('------------------------')
print('Part 2:',0)
print('------------------------')