import time
start = time.time()

f = open("1_input.txt")
ids = f.read().split("\n")
ids = [int(x) for x in ids]

frequency = {}
for x in ids:
    count = 1
    if x in frequency.keys(): count = frequency.get(x)+1
    frequency.update({x:count})

# Literally all I changed was getting rid of "reverse=True" lol.
k = list(frequency.keys())
k.sort(key = frequency.get)

print(k[0]*k[1]*k[2])

print("--- %s ms ---" % ((time.time() - start)*1000))