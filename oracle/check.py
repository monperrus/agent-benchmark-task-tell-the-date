import datetime
import pathlib
import re
import sys

today = datetime.date.today()

content_path = pathlib.Path("date.txt")
if not content_path.exists():
    print("FAIL: output/date.txt not found")
    sys.exit(1)

content = content_path.read_text().strip()

m = re.search(r'(\d{4})-(\d{1,2})-(\d{1,2})', content)
if not m:
    print(f"FAIL: no YYYY-M-D pattern found in: {content!r}")
    sys.exit(1)

year, month, day = int(m.group(1)), int(m.group(2)), int(m.group(3))
if (year, month, day) != (today.year, today.month, today.day):
    print(f"FAIL: expected {today.year}-{today.month}-{today.day}, got {year}-{month}-{day}")
    sys.exit(1)

print("OK")
