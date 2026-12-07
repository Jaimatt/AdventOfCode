import time
from collections import deque
import re
start = time.time()
buttons = open('5_input.txt').read().split(" ")

# data structure 1: queue for numbers to explore
q = deque()
q.append(0)

# data structure 2: the numbers we've explored, and their minDistances
reachable = {
    0:0
}

# all the button functions
def appendButton(number,button):
    b = int(button[1:-1])
    if number==0: return b
    return number*10+b
def multiplyButton(number,button):
    b = int(button[2:-1])
    return number * b
def divideButton(number,button):
    b = int(button[2:-1])
    return int(number / b)
def mapButton(number,button):
    f,t = button[1], button[-2]
    aug = str(number).replace(f,t)
    return int(aug)
def octalButton(number,button):
    return int(oct(number)[2:])
def backspaceButton(number,button):
    return int(number/10)

def chooseButton(number,button):
    out = 0
    if re.search("\\*",button): out = multiplyButton(number,button)
    elif re.search("/",button): out = divideButton(number,button)
    elif re.search("->",button): out = mapButton(number,button)
    elif re.search("oct",button): out = octalButton(number,button)
    elif re.search("bksp",button): out = backspaceButton(number,button)
    else: out = appendButton(number,button)
    
    return out if out < 10000 else number


# explore some number
def explore(number):
    depth = reachable[number]
    
    for b in buttons:
        num = chooseButton(number, b)
        if num in reachable: continue
        reachable[num] = depth + 1
        q.append(num)

while True:
    if not q: break
    num = q.popleft()
    explore(num)
    
    
print(sum(reachable.keys()))

print("--- %s ms ---" % ((time.time() - start)*1000))