from pathlib import Path

EMOJI = "\N{MONEY WITH WINGS}"


def write_entry(out_dir):
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    # bytes, not text: no newline translation can sneak into the entry
    target.write_bytes(EMOJI.encode("utf-8"))
    return target


if __name__ == "__main__":
    written = write_entry("/output").read_bytes()
    if written.decode("utf-8") != EMOJI or len(written) != 4:
        raise SystemExit(f"entry.txt is wrong: {written!r}")
