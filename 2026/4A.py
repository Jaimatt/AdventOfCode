import time
import math
start = time.time()
barcodes = open('4_input.txt').read().split("\n")
    
# This code gets a barcode, and an instruction length, and checks if an instruction of that length can work.
def checkInstLength(barcode, l):
    
    # Create the dummy instruction
    inst = "?" * l
    
    # Run a loop through each "block" the instruction defines.
    for k in range(math.ceil(len(barcode)/l)):
        bcSection = barcode[k*l:(k+1)*l]
        bcSection = bcSection + "?" * (len(inst) - len(bcSection))
                
        # Going through each symbol in this "block":
        # 1 - update the instruction with new data from block
        # 2 - if there's ever a discrepency, abort and say the instruction length is impossible
        for j in range(l):
            if inst[j] == "?":
                inst = inst[:j] + bcSection[j] + inst[j + 1:]
                continue
            if inst[j] != bcSection[j] and bcSection[j] != "?":
                return False
    return True

# Go through the barcodes...
total = 0
for bc in barcodes:
    # try each possible instruction length...
    for i in range(len(bc)):
        
        # If we can't use that instruction continue, otherwise save and move on to next barcode
        if not checkInstLength(bc,i+1): continue
        total += i+1
        break
        
print(total)

print("--- %s ms ---" % ((time.time() - start)*1000))