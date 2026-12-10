import time
import math
_s = time.time()
i = open('8_input.txt').read()

code = i.split("\n")[0].split()[1]
start = int(i.split("\n")[1].split()[2]) + 100000000000000
length = int(i.split("\n")[2].split()[2])

def charAtIndex(i):
    if i<len(code): return code[i]
    N = math.floor((1+math.sqrt(1+8*i-8*len(code)))/2)
        
    # map i onto the range 0 - N
    # by taking the preamble, then the sum of preceeding letters
    i = (i - len(code) - int((N**2-N)/2))
    
    # Then reverse the indexing, so anything becomes its compliment N-1
    i = N-1 - i
    
    # Finally, add N-1, because we're not actually starting at 0, but at N-1
    i = i + N-1
        
    return charAtIndex(i)

# print the string we requested
for i in range(start,start+length):
    print(charAtIndex(i-1),end="")
print()

print("--- %s ms ---" % ((time.time() - _s)*1000))