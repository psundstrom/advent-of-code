print('2026 - Day 7')

from collections import defaultdict

with open('./2026/Day7/input.txt') as file:
    lines = [line.rstrip() for line in file]


POS = {}

INST = []

IDS = set()

for line in lines:
    parts = line.split()
    me = parts[0]
    IDS.add(me)
    if 'from' in line:
        origin = parts[-1]
        IDS.add(origin)
        dist = tuple([int(n) for n in parts[-3].split(',')])
        INST.append(('from',me,origin,dist))
    if 'between' in line:
        INST.append(tuple(['between', me, parts[-3], parts[-1]]))
        IDS.add(parts[-1])
        IDS.add(parts[-3])
    if 'is at' in line:
        POS[me] = tuple([int(n) for n in parts[-1].split(',')])

def replace(a,b):
    # replace a with b everywhere
    for i,inst in enumerate(INST):
        newinst = list(inst)
        for j,item in enumerate(newinst):
            if item==a:
                newinst[j]=b
        if inst != tuple(newinst):
            # if tuple(newinst) not in INST:  # and tuple([newinst[k] for k in [0,1,3,2]]) not in INST:
            INST[i] = tuple(newinst)


def dealias():
    replaced = True
    while replaced:
        replaced = False
        for i,inst1 in enumerate(INST):
            if replaced:
                break
            for inst2 in INST[i:]:
                if inst1==inst2:
                    continue
                if inst1[0]!=inst2[0]:
                    continue
                if inst1[0]=='between':
                    a1=inst1[1]
                    a2=inst2[1]
                    b1=inst1[2]
                    b2=inst2[2]
                    c1=inst1[3]
                    c2=inst2[3]
                    if a1==a2:
                        if b1==b2 and c1!=c2:
                            #ALIAS replace c2 with c1 everywhere
                            replace(c2, c1)
                            replaced=True
                            break
                        if b1!=b2 and c1==c2:
                            #ALIAS replace b2 with b1 everywhere
                            replace(b2,b1)
                            replaced=True
                            break
                        if b1==c2 and c1!=b2:
                            #ALIAS replace c2 with b1 everywhere
                            replace(b2,c1)
                            replaced=True
                            break
                        if b1!=c2 and c1==b2:
                            #ALIAS replace b2 with c1 everywhere
                            replace(c2,b1)
                            replaced=True
                            break
                        continue
                    elif a1!=a2:
                        if b1==b2 and c1==c2:
                            # ALIAS replace a2 with a1 everywhere
                            replace(a2,a1)
                            replaced=True
                            break
                        if b1==c2 and c1==b2:
                            # ALIAS replace a2 with a1 everywhere
                            replace(a2,a1)
                            replaced=True
                            break
                        continue
                    else:
                        assert False
                elif inst1[0]=='from':
                    d1 = inst1[3]
                    d2 = inst2[3]
                    m1 = inst1[1]
                    m2 = inst2[1]
                    o1 = inst1[2]
                    o2 = inst2[2]
                    if d1!=d2:
                        continue
                    if m1 == m2 and o1 != o2:
                        replace(o2,o1)
                        replaced=True
                        break
                    if m1 != m2 and o1 == o2:
                        replace(m2,m1)
                        replaced=True
                        break
                    continue
                else:
                    continue

        if not replaced:
            break

def merge():
    for key1, value1 in POS.items():
        for key2, value2 in POS.items():
            if key1==key2:
                continue
            if value1==value2:
                # same position, merge names
                replace(key2, key1)

print(len(INST))
dealias()
INST = list(set(INST))
print(len(INST))
input()

while INST:
    INST.sort(key=lambda x: [1 for c in x if c in POS], reverse=True)
    inst = INST.pop(0)
    if inst[0] == 'from' and inst[1] not in POS and inst[2] in POS:
        # If instruction indicates a distance, and the origin is known
        me = inst[1]
        origin = inst[2]
        dist = inst[3]
        POS[me] = (POS[origin][0]+dist[0],POS[origin][1]+dist[1])
        continue
    if inst[0] == 'from' and inst[2] not in POS and inst[1] in POS:
        # If instruction indicates a distance, and the origin is unknown
        me = inst[1]
        origin = inst[2]
        dist = inst[3]
        POS[origin] = (POS[me][0]-dist[0],POS[me][1]-dist[1])
        continue
    if inst[0] == 'between' and inst[2] in POS and inst[3] in POS:
        me = inst[1]
        p1 = POS[inst[2]]
        p2 = POS[inst[3]]
        POS[inst[1]] = ((p1[0]+p2[0])//2,(p1[1]+p2[1])//2)
        continue
    if inst[0] == 'between' and inst[1] in POS and inst[2] in POS and inst[3] not in POS:
        pm = POS[inst[1]]
        p1 = POS[inst[2]]
        POS[inst[3]] = (2*pm[0] - p1[0],2*pm[1] - p1[1])
        continue
    if inst[0] == 'between' and inst[1] in POS and inst[3] in POS and inst[2] not in POS:
        pm = POS[inst[1]]
        p2 = POS[inst[3]]
        POS[inst[2]] = (2*pm[0] - p2[0],2*pm[1] - p2[1])
        continue
    INST.append(inst)
    merge()
    if 'SHOVEL' in POS and 'X' in POS:
        break
    if len(INST)<=426:
        break
    print(len(INST))

print(len(INST))
print(len(list(set(INST))))
dealias()
print(len(INST))
print(len(list(set(INST))))


for inst in INST:
    print(inst)
    print([f'{c}: {POS[c]}' for c in inst if c in POS])
    input()

# print(INST[532])
# print(alias)
    # HMG==DS
    # BKFKJ==HH



    


print('------------------------')
print('Part 1:',f'{POS['SHOVEL'][0]},{POS['SHOVEL'][1]}')
print('------------------------')
print('Part 2:',0)
print('------------------------')