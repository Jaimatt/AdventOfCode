import time
start = time.time()
a = open('22.txt').read().split()

boxes = [[{'x':int(x.split(',')[0]),'y':int(x.split(',')[1]),'z':int(x.split(',')[2])} for x in b.split('~')] for b in a]

def lowest(a): return a[0]['z']
boxes.sort(key=lowest)

def rangesIntersect(a,b):
    low = max(min(a), min(b))
    high = min(max(a), max(b))
    return low <= high

def spaceUnder(i,bs):
    box = bs[i]
    # no space under if on floor
    if box[0]['z'] == 1: return False

    # go through each box:
    for b in bs[:i]:
        # don't bother check if not in the layer underneath us
        if not rangesIntersect([b[0]['z'],b[1]['z']],[box[0]['z']-1,box[0]['z']-1]): continue

        # check for object under us

        if rangesIntersect([box[0]['x'],box[1]['x']],[b[0]['x'],b[1]['x']]) and rangesIntersect([box[0]['y'],box[1]['y']],[b[0]['y'],b[1]['y']]):
            return False

    return True

def applyGravity(bs):
    count = 0
    counted = False
    i=0
    while i < len(bs):
        if spaceUnder(i,bs):
            bs[i][0]['z'] += -1
            bs[i][1]['z'] += -1
            if not counted:
                count += 1
                counted = True
        else:
            i+=1
            counted = False
    return bs, count

boxes, c = applyGravity(boxes)
print("one")
print(c)

# At this point, we're just gonna assume that worked... now we need to check which stacks are stable after removing an element

# Do the checks:

fallen = 0
for k, box in enumerate(boxes):
    boxSet = boxes[:k] + boxes[k+1:]
    # print(boxSet)
    fallen += applyGravity(boxSet)[1]    

print('two')
print(fallen)

print("--- %s ms ---" % ((time.time() - start)*1000))

# This took EVEN LONGER than part A, 834612 ms = 14mins
# Ans: 57803
# Except, it was wrong. Too low
