import sys
import math

n = int(input())  # Number of elements which make up the association table.
q = int(input())  # Number Q of file names to be analyzed.

types_mime = {}

for i in range(n):
    # ext: file extension
    # mt: MIME type.
    ext, mt = input().split()
    
    types_mime[ext.lower()] = mt

for i in range(q):
    fname = input().split('.')
    
    if len(fname) > 1 and fname[-1].lower() in types_mime:
        print(types_mime[fname[-1].lower()])
    else:
        print("UNKNOWN")