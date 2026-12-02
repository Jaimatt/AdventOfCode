import time
start = time.time()
program = open('2_input.txt').read()

vals = {
    "r" : 0,
    "o" : 1,
    "y" : 2,
    "g" : 3,
    "b" : 4,
    "v" : 5
}

distance = 0
state = 0

for p in program:
    step = (vals[p] - state) % 6
    distance += 6 if step == 0 else step
    state = vals[p]
    
print(distance)

print("--- %s ms ---" % ((time.time() - start)*1000))