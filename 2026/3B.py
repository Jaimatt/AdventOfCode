import time
start = time.time()
i = open('3_input.txt').read()

# turn into an indexable array
forest = [[x for x in y] for y in i.split("\n")]

# reading top to bottom, left to right, each point on a square is labelled in order by which is accessed first.
# We'll run through each pair of trees (1 and 2) and see if there is a 3 and 4.

# Create the list of trees
trees = []
for r,row in enumerate(forest):
    for c,col in enumerate(row):
        if col == "#": trees.append((r,c))

def checkSquare(pointA,pointB):
    # Get the other points of the square
    deltaR = pointB[0] - pointA[0]
    deltaC = pointB[1] - pointA[1]
    pointC = (pointB[0] + deltaC , pointB[1] - deltaR)
    pointD = (pointC[0] - deltaR, pointC[1] - deltaC)
    
    # Give up if not a tree
    if pointC not in trees or pointD not in trees: return False
    
    # Make sure that points 1 and 2 ARE 1 and 2
    if trees.index(pointC) < trees.index(pointA): return False
    if trees.index(pointD) < trees.index(pointA): return False
    
    # Otherwise it counts
    return True
    

# Go through each pair of trees.
squares = 0
for i,t in enumerate(trees):
    first = t
    for j,s in enumerate(trees[i+1:]):
        second = s
        squares += checkSquare(first,second)
        

print(squares)

print("--- %s ms ---" % ((time.time() - start)*1000))