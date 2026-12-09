import time
start = time.time()
instructions = open('7_input.txt').read().split("\n")

instruct = [{"name":"_A","data":[0,0],"rel":"_B"}]
points = {"_A":(0,0)}

def sum(A,B):
    C = []
    for i in range(len(A)):
        C.append(A[i]+B[i])
    return C

def mid(A,B):
    C = []
    for i in range(len(A)):
        C.append(int((A[i]+B[i])/2))
    return C

for i in instructions:
    words = i.split()
    if "at" in words:
        new = {"name":words[0],"data":[int(x) for x in words[3].split(",")],"rel":None}
    elif "from" in words:
        new = {"name":words[0],"data":[int(x) for x in words[2].split(",")],"rel":[words[-1]]}
    elif "between" in words:
        new = {"name":words[0],"data":None,"rel":[words[3],words[5]]}
    instruct.append(new)

while instruct:
    # break out if we find the shovel
    if "SHOVEL" in points.keys(): break
    
    
    pop = []
    for i,inst in enumerate(instruct):
                
        # skip / remove if we already know where it is
        if inst["name"] in points.keys():
            pop.append(i)
            continue
        
        # add a known point
        if inst["rel"] == None:
            points[inst["name"]] = inst["data"]
        
        # add relative point
        elif len(inst["rel"]) == 1 and inst["rel"][0] in points.keys():
            points[inst["name"]] = sum(points[inst["rel"][0]],inst["data"])
            
        # add a between point
        elif len(inst["rel"]) == 2 and inst["rel"][0] in points.keys() and inst["rel"][1] in points.keys():
            points[inst["name"]] = mid(points[inst["rel"][0]],points[inst["rel"][1]])
    
    pop.reverse()
    for p in pop:
        instruct.pop(p)

print(points["SHOVEL"][0],end="")
print(",",end="")
print(points["SHOVEL"][1])


print("--- %s ms ---" % ((time.time() - start)*1000))