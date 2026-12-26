ENTRY = "3pm. you've lifted me three times hoping i'd refilled myself. i'm ceramic, not middle management — i can't delegate this. action item: coffee."

assert 1 <= len(ENTRY) <= 160
assert "\n" not in ENTRY

with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")

print(ENTRY)
