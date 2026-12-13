from pathlib import Path
import re

# Regular expression to match standard email addresses without capturing trailing punctuation
EMAIL_PATTERN = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"


def extract_emails():
    # Resolve input and output paths relative to this script's folder
    base_dir = Path(__file__).resolve().parent
    input_path = base_dir / "input.txt"
    output_path = base_dir / "emails.txt"

    # Check whether input.txt exists before trying to read it
    if not input_path.exists():
        print(f"Error: Input file not found at {input_path}")
        return

    # Read the input text using UTF-8 encoding
    text = input_path.read_text(encoding="utf-8")

    # Find all matching email addresses in order, keeping duplicates
    emails = re.findall(EMAIL_PATTERN, text)

    # Write each matched email on its own line (or create an empty file if none found)
    output_content = "\n".join(emails) + "\n" if emails else ""
    output_path.write_text(output_content, encoding="utf-8")

    print(f"Found {len(emails)} email address(es).")
    print(f"Output saved to: {output_path}")


if __name__ == "__main__":
    extract_emails()
