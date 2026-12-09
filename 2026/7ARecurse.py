import time
start = time.time()
instructions = open('7_input.txt').read().split("\n")

instruct = {"_A":{"type":"at","data":[0,0],"rel":None}}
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

def positionOf(X):
    instruction = instruct[X]
    if instruction["type"] == "at": 
        return instruction["data"]
    if instruction["type"] == "from": 
        return sum(instruction["data"], positionOf(instruction["rel"]))
    if instruction["type"] == "between":
        return mid(positionOf(instruction["rel"][0]), positionOf(instruction["rel"][1]))

def format(X):
    return str(X[0]) + "," + str(X[1])

for i in instructions:
    words = i.split()
    # if words[0] in instruct: print('anomoly', words[0])
    if "at" in words:
        instruct[words[0]] = {"type":"at","data":[int(x) for x in words[3].split(",")],"rel":None}
    elif "from" in words:
        instruct[words[0]] = {"type":"from","data":[int(x) for x in words[2].split(",")],"rel":words[-1]}
    elif "between" in words:
        instruct[words[0]] = {"type":"between","data":None,"rel":[words[3],words[5]]}

print(format(positionOf("SHOVEL")))

print("--- %s ms ---" % ((time.time() - start)*1000))