# AOC 2024-xx
# xxx
test=0
debug=1
day="3b"
import re


filename = "AOC-2024-" + day[:len(day)-1]
if test:
    filename += "-test"
filename += ".txt"
print( day, filename )

total = 0
items = 0

with open( filename, "r" ) as file:
    for line in file:
        # strip don'ts
        parts = re.split( r'don\'t\(\).*?do\(\)', line )
        if debug:
            print( parts )
        last = re.split( r'don\'t\(\).*', parts[-1] )
        print( ">>>", parts[-1] )
        print( ">>>", last )
        for p in parts:
            if debug:
                print( p )
            res = re.findall(r'mul\((\d+)\,(\d+)\)', p )
            if debug:
                print( res )
            for el in res:
                x, y = int(el[0]), int(el[1])
                if x < 1000 and y < 1000:
                    total += x * y
                    items += 1
                else:
                    print( "*** Out of range", x, y )
            if debug:
                print( items, total, p )
    print( items, total, line[:len(line)-1] )

print( day, "Answer is", items, total )
