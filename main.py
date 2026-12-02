import os

LINE = "Sorry I'm late — I left early to beat the traffic, but the traffic heard about it and left early too."


def _resolve_output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.dirname(os.path.abspath(__file__))


def main():
    out_dir = _resolve_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    entry_path = os.path.join(out_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
        fh.write("\n")
    print(f"wrote {entry_path}")


if __name__ == "__main__":
    main()
