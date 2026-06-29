path = r'C:\Users\Admin\Documents\codex work\_make_collages.py'
with open(path, 'rb') as f:
    data = f.read()
txt = data.decode('utf-8')

# Fix 1: subtitle line spanning 3 lines
import re
txt = re.sub(r'    draw\.text\(\(cw//2, hh//2 \+ 14\), "\n.*?\n", fill=', '    draw.text((cw//2, hh//2 + 14), "【绿脉·休憩岛】· 9页PPT设计方案", fill=', txt, flags=re.DOTALL)

# Fix 2: footer line
txt = re.sub(r'    ftxt = "\[\n.*?\n\]· " \+ s\["name"\]', '    ftxt = "【绿脉·休憩岛】· " + s["name"]', txt, flags=re.DOTALL)

with open(path, 'wb') as f:
    f.write(txt.encode('utf-8'))
print('Fixed')
