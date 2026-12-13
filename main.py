import os

TEXT = (
    "The config is 400 lines because line 12 says `enabled: true` — "
    "the other 399 are the incident report, the postmortem, and the "
    "three approvals from the last time someone flipped it to false "
    "and Hello World went dark for six hours."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
