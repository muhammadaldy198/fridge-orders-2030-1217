# 2030 prediction entry: one line, written to entry.txt.
# Mechanism: future tech arrives, human habit wins anyway.
import os

LINE = (
    "By 2030 my fridge will order groceries, my car will drive itself, "
    "and I will still stand in the kitchen asking what there is to eat."
)

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
