import sys


input = open(sys.argv[1])
distance = 0
for i in input:
    i = list(''.join(i.split("\n")))
key = {'r':1,'o':2,'y':3,'g':4,'b':5,'v':6}
curr = 'r'

newlist = []
optimalOrder = ['r','v','b','g','y','o']

def findLetter(letter,newlist):
    for waypoint in enumerate(i):
        if waypoint[1] == letter:
                newlist.append(letter)
                i[waypoint[0]] = "NULL"

for j in optimalOrder:
    findLetter(j,newlist)


for waypoint in enumerate(newlist):
    if waypoint[1] == curr:
        distance +=6
    elif key.get(waypoint[1]) > key.get(curr):
        distance += (key.get(waypoint[1]) - key.get(curr))
    else:
        distance += 6 - (key.get(curr) - key.get(waypoint[1]))
    
    curr = waypoint[1]

print(distance)


