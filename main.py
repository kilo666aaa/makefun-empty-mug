import os

text = "It's 3 PM. I'm empty, you're fading, and we both know coffee is the only meeting that matters. Refill me."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(text)
print(text)
