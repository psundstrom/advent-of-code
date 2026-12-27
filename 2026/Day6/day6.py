from collections import defaultdict

print('2026 - Day 6')

with open('./2026/Day6/input.txt') as file:
    lines = [line.rstrip() for line in file]

G1 = defaultdict(set)
G2 = defaultdict(set)

for line in lines:
    parts = line.split('-')
    s = int(parts[0])
    for t in parts[1].split(','):
        G1[s].add(int(t))
        G2[s].add(int(t))
        G1[int(t)].add(s)
        G2[int(t)].add(s)

def eliminate(id,G):
    for g in G:
        if id in G[g]:
            G[g].remove(id)
    G.pop(id)

def peel(G):
    graph = G.copy()
    ids = [n for n,v in graph.items()]
    while len(graph)>1:
        removal=[]
        for id in ids:
            if len(graph[id])<4:
                removal.append(id)
        for id in removal:
            # print(G)
            # print('removing',id)
            eliminate(id,graph)
    return [n for n,v in graph.items()][0]

def untangle(G):
    coords = dict()
    # find a corner
    for n,v in G.items():
        if len(v)==2:
            coords[n]=(0,0)
            break
    corner = n

    # from the corner, traverse one edge 
    # and assign coordinates starting at 0,0
    n = list(G[corner])[1]
    coords[n]=(0,1)
    while len(G[n])>2:
        options = [id for id in G[n] if id not in coords]
        options.sort(key=lambda x: len(G[x]))
        next = options[0]
        coords[next]=(coords[n][0],coords[n][1]+1)
        n = next
    # loop row by row and assign coordinates based on neighbours
    for r in range(0,40):
        q = sorted([n for n,c in coords.items() if coords[n][0]==r], key=lambda x: coords[x][1])
        # print(q)
        neighbours = sorted(G[q[0]], key=lambda x: len(G[x]))
        coords[neighbours[0]]=(r+1,0)
        for i,n in enumerate(q):
            for m in G[n]:
                if m not in coords:
                    c = coords[n]
                    coords[m] = (c[0]+1,c[1])
    return coords

coords = untangle(G2)

# The light with ID 1 goes at coordinates 47,30.
# The light with ID 2 goes at coordinates 29,59.
# The light with ID 3 goes at coordinates 56,35.
found=False
for o1,o2 in [(1,0),(0,1)]:
    for m1,m2 in [(1,1), (-1,-1),(1,-1),(-1,1)]:
        offset1 = (coords[1][o1]*m1-47, m2*coords[1][o2]-30)
        offset2 = (coords[2][o1]*m1-29, m2*coords[2][o2]-59)
        offset3 = (coords[3][o1]*m1-56, m2*coords[3][o2]-35)
        if offset1 == offset2 == offset3:
            found=True
            break
    if found:
        break

p1=peel(G1)
p2 = m1*coords[2026][o1]-offset1[0], m2*coords[2026][o2]-offset1[1]

print('------------------------')
print('Part 1:',p1)
print('------------------------')
print('Part 2:',p2)
print('------------------------')