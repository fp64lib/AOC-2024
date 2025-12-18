# AOC 2024-xx
# xxx
test=0
debug=0
day="3a"
import re

def doWork( s ):
    answer = ""
	#...
    return answer

filename = "AOC-2024-" + day[:len(day)-1]
if test:
    filename += "-test"
filename += ".txt"
print( day, filename )

total = 0
items = 0

with open( filename, "r" ) as file:
    for line in file:
        res = re.findall(r'mul\((\d+)\,(\d+)\)', line)
        if debug:
            print( res )
        for el in res:
            x, y = int(el[0]), int(el[1])
            total += x * y
            items += 1
    print( items, total, line[:len(line)-1] )

print( day, "Answer is", items, total )
