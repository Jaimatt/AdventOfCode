import time
start = time.time()
inst = open('11_input.txt').read().split("\n")

inst = [x if "if" not in x else x + " else acc" for x in inst]
acc = 2026
exec("\n".join(inst))
print(acc)

print("--- %s ms ---" % ((time.time() - start)*1000))