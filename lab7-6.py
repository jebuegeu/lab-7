import re

f = open('text.txt')
a = []
for i in f:
    words = re.findall(r'[^\W\d_]+', i)
    a.extend(words)
f.close()
longest = max(a, key=len)
print(longest)