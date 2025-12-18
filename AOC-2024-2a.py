# AOC 2024-2a: Detect number of safe reports
# report is safe, if between every number there is a delta of 1-3 
#and all are increasing or / decreasing
test=0
debug=0
day="2a"

def sign(x):
    if x<0:
        return -1
    elif x>0:
        return 1
    else:
        return 0

filename = "AOC-2024-" + day[:len(day)-1]
if test:
    filename += "-test"
filename += ".txt"
print( day, filename )

total = 0

with open( filename, "r" ) as file:
    for line in file:
        intLine = list(map(int,line.split()))
        diff = [y-x for x,y in zip(intLine[:len(intLine)-1],intLine[1:])]
        ma = max(diff)
        mi = min(diff)
        if debug:
            print( intLine, diff, ma, mi )
        if sign(ma) == sign(mi):
            if (sign(ma) > 0 and ma<4 and mi>0) or (sign(ma)<0 and mi > -4 and ma <0):
                total += 1
        print( total, "|", line[:len(line)-1], ma, mi )

print( day, "Answer is", total )
