import sys

id = dict()
answermax = 1
answermin = 1
input = open(sys.argv[1])

for i in input:
    i = ''.join(i.split("\n"))
    if i in id:
        id[i] +=1
    else:
     id.update({i:1})

for i in range(3):
    largest = max(id,key= id.get)
    answermax *= int(largest)
    id.pop(largest)
    
for i in range(3):
    smallest = min(id,key= id.get)
    answermin *= int(smallest)
    id.pop(smallest)

print(answermax)
print(answermin)