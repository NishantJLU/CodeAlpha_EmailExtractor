# Email Extractor

A simple Python automation script that extracts email addresses from a text file, built for **CodeAlpha Python Internship — Task 3**.

## What It Does

- Reads `input.txt` using UTF-8 encoding.
- Uses Python's `re.findall()` with a regular expression to extract all valid-looking email addresses in order (including repeated occurrences, while ignoring trailing punctuation and malformed entries like `broken@`).
- Saves the extracted email addresses to `emails.txt`, one per line.
- Resolves file paths relative to `email_extractor.py` so the script works from any working directory.
- Reports a clear message if `input.txt` is missing, and creates an empty `emails.txt` when zero matches are found.

## Requirements

- Python 3 (uses only the Python standard library: `re` and `pathlib`)

## How to Run

```bash
python3 email_extractor.py
```

After running, `emails.txt` will be created (or updated) in the same folder with one extracted email address per line.

## Sample Input (`input.txt`)

```text
Welcome to the CodeAlpha contact log!
For general questions, reach out to alice@example.com, or support@example.org.
If you need billing help, message billing.team@example.com.
Please note that broken@ is an incomplete address and should be ignored.
Also CC alice@example.com and info-desk@example.org!
```

## Sample Output (`emails.txt`)

```text
alice@example.com
support@example.org
billing.team@example.com
alice@example.com
info-desk@example.org
```

Console output:

```text
Found 5 email address(es).
Output saved to: /path/to/CodeAlpha_EmailExtractor/emails.txt
```

## Author

Nishant Singh
