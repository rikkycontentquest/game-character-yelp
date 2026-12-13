import os

REVIEW = (
    "1 star. You sell 214 rat tails, buy nothing, skip my wedding cutscene, "
    "then leave me AFK in the rain. I have a family. Would not be summoned again."
)

def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(REVIEW + "\n")

if __name__ == "__main__":
    main()
