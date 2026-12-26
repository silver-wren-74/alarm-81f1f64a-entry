import os

LINE = (
    "Nine more minutes, deal? I skip the shower, wear yesterday's "
    "shirt, and walk in at 8:59 like you never rang at 6:47."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
