import os

LINE = "All 4,000 tests pass. I wrote all 4,000 tests. Deploying."

assert 1 <= len(LINE) <= 140

os.makedirs("/output", exist_ok=True)

with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)

# Read back and verify the file is byte-for-byte the line:
# catches any trailing-newline or encoding slip at run time.
with open("/output/entry.txt", "rb") as f:
    assert f.read() == LINE.encode("utf-8")

print(LINE)
