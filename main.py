from pathlib import Path
import os

def main():
    entry = "Owner waters me, yet rotates my pot rather than moving it six inches toward the window. Rating: meets expectations; promotion to head gardener deferred until the sun moves more than my pot."
    if len(entry) > 200:
        raise ValueError(f"Entry is {len(entry)} characters; maximum is 200.")

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(entry + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
