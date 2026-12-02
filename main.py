import os

os.makedirs("/output", exist_ok=True)

entry = """SPF 50: the only thing standing between you and a very public, very sparkly death. Buy the bottle, keep the cape, skip the sunrise — immortality looks better without the sunburn."""

with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(entry)
