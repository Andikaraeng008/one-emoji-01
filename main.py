import os

# Gate: isi file output cuma satu emoji, 1-280 karakter, tanpa newline di ujung.
EMOJI = "\U0001F573"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
    f.write(EMOJI)
