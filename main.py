import os

TEXT = "Restart Required to Install Updates: your 40 unsaved tabs will be fine, probably, and this update cannot wait — it has been waiting longer than you have been working."
assert 1 <= len(TEXT) <= 199 and TEXT.strip()
# Gate: 1-199 chars, one line — the brutally honest Restart Required popup, mid-work.

os.makedirs('/output', exist_ok=True)
open('/output/entry.txt', 'w', encoding='utf-8').write(TEXT)
