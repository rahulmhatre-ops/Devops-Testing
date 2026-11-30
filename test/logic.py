from collections import Counter
import re

pattern = re.compile(r'"\s(\d{3})\s')
counts , bad = Counter(), 0

with open("logfile") as f:
    for line in f:
        m = pattern.search(line)
        if m:
            counts[m.group(1)] += 1
        else:
            bad += 1
            
for code, n in counts.most_common():
    print(code, n)            