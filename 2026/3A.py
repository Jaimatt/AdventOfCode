import time
start = time.time()
i = open('3_input.txt').read()

# turn into an indexable array
forest = [[x for x in y] for y in i.split("\n")]

# given two points in one row, determine if they are part of a square
def checkIfSquare(row,topLeft,topRight):
    range = topRight - topLeft
    if row + range >= len(forest): return False
    return forest[row+range][topLeft] == "#" and forest[row+range][topRight] == "#"

# iterate through each row
squares = 0
for r, row in enumerate(forest):
    # get the indexes of the trees in this row
    treeSpots = [i for i,x in enumerate(row) if x=="#"]
    
    # for each pair of trees, check if they form a square
    for a, pointA in enumerate(treeSpots):
        for b, pointB in enumerate(treeSpots[a+1:]):
            squares += checkIfSquare(r,pointA,pointB)
    
print(squares)

print("--- %s ms ---" % ((time.time() - start)*1000))