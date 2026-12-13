import sys
input = open(sys.argv[1])
barcodes = []
for i in input:
    barcodes.append(list(''.join(i.split("\n"))))
    
print(barcodes)