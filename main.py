import os

MOVE = "Drench the drained noodles with black vinegar, pour smoking oil over minced garlic and chilli so it sizzles and blooms"
PAYOFF = "glossy, sweet-sour and fiery, straight off a Xi'an stall"
ENTRY = MOVE + " — " + PAYOFF + "."

assert 1 <= len(ENTRY) <= 180, len(ENTRY)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
