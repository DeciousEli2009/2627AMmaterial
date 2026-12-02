with open("data.txt","r") as file:
    f = file.readlines()

cleanData = []

for n in f:
    cleanData.append(n.rstrip())

print(cleanData)

unique=[]
counterList=[]
for n in f:
    if not(n in unique):
        unique.append(n.rstrip)
        counterList.append(0)

print(len(cleanData))
print(len(unique))

for u in unique:
    for n in cleanData:
        if u == n.rstrip():
            print(u,unique.index(u))
            counterList[unique.index(u)]+=1

print(counterList)

for i in range(len(unique)):
    print(unique[i],counterList[i])



print(max(counterList))
print(counterList.index(max(counterList)))































