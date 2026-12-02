import sys
from collections import Counter

numbers = [int(l.strip()) for l in sys.stdin.readlines() if l.strip()]
frequencies = Counter(numbers)
most_common = sorted(frequencies.most_common(), key=lambda x: x[1], reverse=True)
print("most common: ", most_common[0][0] * most_common[1][0] * most_common[2][0])
most_common.reverse()
# least common
print("least common: ", most_common[0][0] * most_common[1][0] * most_common[2][0])
