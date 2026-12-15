import os
line = "At 3%, I have seen you scroll through dinner, film fireworks you'll never watch, and ask for my flashlight to find your charger."
os.makedirs("/output", exist_ok=True)
open("/output/entry.txt", "w").write(line + "\n")
print(line)
