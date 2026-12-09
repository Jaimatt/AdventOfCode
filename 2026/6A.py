import time
start = time.time()
i = open('6_input.txt').read()

# function to add a connection to the dictionary
def addCon(fro,to):
    if fro in connections:
        connections[fro].add(to)
    else:
        connections[fro] = set([to])
# function to completely remove a light from the graph  
def removeCon(c):
    vals = connections[c]
    connections.pop(c)
    for v in vals:
        connections[v].remove(c)

connections = {}
# convert to connections dictionary: make sure to add both directions of path
for c in i.split("\n"):
    key = int(c.split("-")[0])
    vals = [int(x) for x in c.split("-")[1].split(",")]
    for v in vals:
        addCon(key,v)
        addCon(v,key)

# continually remove all lights with fewer than 4 connections until only one remains
while len(connections) > 1:
    nonfours = []
    for c in connections:
        if len(connections[c]) != 4:
            nonfours.append(c)
    for nf in nonfours:
        removeCon(nf)

print(list(connections.keys())[0])
    
print("--- %s ms ---" % ((time.time() - start)*1000))

# Thanks to
# https://nickymeuleman.netlify.app/blog/aoc2026-day06/
# For suggesting peeling off outer layers one by one until only the light is left.