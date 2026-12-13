import sys
input = open(sys.argv[1])
grid = []
for i in input:
    grid.append(list(''.join(i.split("\n"))))
    
validSquare = set()


for i in enumerate(grid):
    for j in enumerate(i[1]):
        if j[1] == '#':
            tup = (i[0],j[0])
            validSquare.add(tup)
            
d = len(i[1])

length = 1
numsquare = 0
for i in range(d):
    for i in validSquare:
        x,y = i
        if (x+length,y) in validSquare and  (x+length,y+length) in validSquare and (x,y+length) in validSquare:
            numsquare+=1   
    length+=1

print(numsquare)