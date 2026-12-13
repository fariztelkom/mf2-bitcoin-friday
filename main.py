import os

TEXT = (
    "Bitcoin $49,300 next Friday: spot ETF flows flipped positive this week "
    "and thin holiday liquidity amplifies the push up."
)


def entry_text():
    return TEXT


def write_entry(path):
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(entry_text())


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    created = not os.path.isdir(out_dir)
    os.makedirs(out_dir, mode=0o755, exist_ok=True)
    if created:
        os.chmod(out_dir, 0o755)
    write_entry(os.path.join(out_dir, "entry.txt"))
    os.chmod(os.path.join(out_dir, "entry.txt"), 0o644)


if __name__ == "__main__":
    main()
