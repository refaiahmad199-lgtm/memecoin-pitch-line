import os

# One-line memecoin pitch for make.fun: an invented coin, pitched deadpan
# in a single sentence. Writes exactly that line, no trailing newline.
LINE = "FridgeHum ($HUM): the first coin backed entirely by leftovers nobody will claim, minted at 3am when you open the fridge, stare, and close it."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    os.chmod(path, 0o644)

if __name__ == "__main__":
    main()
