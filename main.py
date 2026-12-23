import os

ENTRY = (
    "hi. it's your mug. it's 3pm, empty since 10. the keyboard got a "
    "wipe-down at lunch. i got nothing. refill by 3:15 or i tell everyone "
    "what you said on mute."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
