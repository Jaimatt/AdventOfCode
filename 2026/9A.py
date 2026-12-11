import time
from _helpers import *
start = time.time()
i = open('9_test.txt').read()
symbolReplace = {"F":"┌","7":"┐","L":"└","J":"┘","-":"─","|":"│",".":"⸱","#":"▓"}
for s in symbolReplace:
    i = i.replace(s,symbolReplace[s])
grid = [c for c in [r for r in i.split("\n")]]

printMap(grid)

# code

print("--- %s ms ---" % ((time.time() - start)*1000))