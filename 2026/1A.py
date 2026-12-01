import time
start = time.time()

# Read in
f = open("1_input.txt")
ids = f.read().split("\n")
ids = [int(x) for x in ids]

# Calculate the frequency of each number
frequency = {}
for x in ids:
    count = 1
    if x in frequency.keys(): count = frequency.get(x)+1
    frequency.update({x:count})

# Sort, as a list of IDs
k = list(frequency.keys())
k.sort(key = frequency.get, reverse=True)

# Print the product of the first three.
print(k[0]*k[1]*k[2])

print("--- %s ms ---" % ((time.time() - start)*1000))