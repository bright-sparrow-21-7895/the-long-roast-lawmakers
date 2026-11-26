import os

# Entry for "The Long Roast: Lawmakers and the File They Cannot Convert" (one sentence, <= 320 chars).
ENTRY = (
    "Honorable members spent three sessions debating the PDF, then printed it, "
    "scanned it, and adjourned to ask their grandchildren what a .docx is."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
