import time
start = time.time()
i = open('8_input.txt').read()

code = i.split("\n")[0].split()[1]
start = int(i.split("\n")[1].split()[2]) + 100000000000000
length = int(i.split("\n")[2].split()[2])

N = 1
while len(code) < start+length:
    segment = code[N-1:N-1+N]
    code = code + segment[::-1]
    N += 1

print(code[start-1:start-1+length])

print("--- %s ms ---" % ((time.time() - start)*1000))