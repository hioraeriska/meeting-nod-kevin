import os

EXCUSE = (
    "Sorry, I nodded in my sleep and apparently approved Gary's "
    "$4,000 team-building alpaca; he's already named it Kevin."
)


def main():
    line = EXCUSE.strip()
    assert 1 <= len(line) <= 160, len(line)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")


if __name__ == "__main__":
    main()
