print('2026 - Day 5')

with open('./2026/Day5/input.txt') as file:
    lines = [line.rstrip() for line in file]

instructions = [d[1:-1] for d in lines[0].split()]

def operate(inst,val):
    if inst=='bksp':
        val = str(val)
        val = val[:-1]
        if len(val)==0:
            val='0'
    if '*' in inst:
        val = val*int(inst[-1])
    if len(inst)==1:
        val = str(val)
        val += inst
    if '/' in inst:
        val = val//(int(inst[-1]))
    if '->' in inst:
        val = str(val)
        val=val.replace(inst[0],inst[-1])
    if inst=='oct':
        val = int(str(oct(val))[2:])
    return int(val)

Q = [(0,3)]
p1 = []
while Q:
    val,n = Q.pop()
    if val not in p1:
        p1.append(val)
    if n==0:
        continue
    for inst in instructions:
        Q.append((operate(inst, val), n-1))

Q = [0]
p2 = []
SEEN = set()
while Q:
    Q.sort()
    val = Q.pop()
    if val in SEEN:
        continue
    SEEN.add(val)
    if val not in p2:
        p2.append(val)
    for inst in instructions:
        new = operate(inst, val)
        if len(str(new))>4:
            continue
        if new not in Q:
            Q.append(new)

print('------------------------')
print('Part 1:',sum(set(p1)))
print('------------------------')
print('Part 2:',sum(set(p2)))
print('------------------------')