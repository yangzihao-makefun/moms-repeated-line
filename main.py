import os

# Mom's most repeated line, in the language she says it in.
# It starts every visit and every phone call the same way.
# Food is the warning, the question and the love language.
# "You look thin" is the verdict no answer can overturn.
# Revised: her exact words, nothing added.
LINE = "“吃了吗？没吃给你下碗面，吃了也再吃两口——你看你瘦的。”"


def entry_text():
    return LINE


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(entry_text() + "\n")
    except OSError:
        pass
    print(entry_text())


if __name__ == "__main__":
    main()
