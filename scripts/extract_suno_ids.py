import re, pathlib
from collections import Counter
t = pathlib.Path(r"C:\Users\Admin\.local\share\opencode\tool-output\tool_2b3f618130010P3fs0hd56u2Ip").read_text("utf-8","ignore")
ids = re.findall(r'/suno-ads/ad/(\d+)', t)
print('total_refs', len(ids), 'unique', len(set(ids)))
for k,v in Counter(ids).most_common(40):
    print(k, v)
