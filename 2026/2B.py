import time
start = time.time()
program = open('2_input.txt').read()

order = "rvbgyo"
# set the initial distance to one, because we'll act like visiting every new colour removes a step
distance = 1

# For every colour add 6*count - 1 steps.
for space in order:
    distance -= 1
    distance += 6 * program.count(space)

# Remove the extra -1 steps for colours at the end we never visit
for space in order[::-1]:
    if space not in program: distance += 1
    else: break
    
print(distance)

print("--- %s ms ---" % ((time.time() - start)*1000))