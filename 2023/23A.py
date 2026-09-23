import time
start = time.time()
i = open('23_test.txt').read()

trails = [[y for y in x] for x in i.split('\n')]

def p(g):
    for row in g:
        for c in row:
            print(c,end=" ")
        print()
    print()

def val(r,c):
    if not (r in range(len(trails)) and c in range(len(trails[0]))): return '#'
    if trails[r][c] == '.': return 0
    return trails[r][c]

p(trails)

def splore(r,c,l=0):
    # edge: end
    if r == len(trails) - 1: return

    me = val(r,c)

    # wall: end
    if me == '#': return

    # hills: progress
    if me == '>': return splore(r,c+1,l+1)
    if me == '<': return splore(r,c-1,l+1)
    if me == '^': return splore(r-1,c,l+1)
    if me == 'v': return splore(r+1,c+1,l+1)

    

print(splore(0,1))

print("--- %s ms ---" % ((time.time() - start)*1000))