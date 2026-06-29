import re
with open(r'D:\codex work\.codex\config.toml', 'r', encoding='utf-8') as f:
    c = f.read()
c = c.replace("D:\\\\codex work\\.codex", "D:\\codex work\\.codex")
c = c.replace("d:\\\\codex work", "d:\\codex work")
with open(r'D:\codex work\.codex\config.toml', 'w', encoding='utf-8') as f:
    f.write(c)
print('Fixed')
