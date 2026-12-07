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
    if re.search("\\*",button): return multiplyButton(number,button)
    if re.search("/",button): return divideButton(number,button)
    if re.search("->",button): return mapButton(number,button)
    if re.search("oct",button): return octalButton(number,button)
    if re.search("bksp",button): return backspaceButton(number,button)
    return appendButton(number,button)


# explore some number
def explore(number):
    depth = reachable[number]
    
    for b in buttons:
        num = chooseButton(number, b)
        if num in reachable: continue
        reachable[num] = depth + 1
        q.append(num)

while True:
    num = q.popleft()
    if reachable[num] == 3: break
    explore(num)
    
    
print(sum(reachable.keys()))

print("--- %s ms ---" % ((time.time() - start)*1000))