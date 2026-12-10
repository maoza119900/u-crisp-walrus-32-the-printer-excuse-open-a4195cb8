import os

os.makedirs("/output", exist_ok=True)
open("/output/entry.txt", "w").write(
    "The printer printed forty pages of memes without blinking, then died on page one of the contract like it knew which one mattered."
)
