import os

ENTRY = "v2.0.0 \u2014 Chair reclassified from furniture to wardrobe after 214 days of clothes storage. Seating support deprecated. (BUG-0207)"


def main():
    assert 1 <= len(ENTRY) <= 160, "entry must be 1-160 characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
