import sys
with open(sys.argv[1]) as f:
for line in f:
if "Failed" in line:
print(line.strip())