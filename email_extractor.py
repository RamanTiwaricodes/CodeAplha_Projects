"""
CodeAlpha - Task 3: Task Automation
Extracts all email addresses from a .txt file and saves them to another file.
"""

import re
import sys
import os

EMAIL_PATTERN = re.compile(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}")


def extract_emails(input_file, output_file="extracted_emails.txt"):
    if not os.path.isfile(input_file):
        print(f"Error: File '{input_file}' not found.")
        return

    with open(input_file, "r", encoding="utf-8", errors="ignore") as f:
        content = f.read()

    emails = sorted(set(EMAIL_PATTERN.findall(content)))

    if not emails:
        print("No email addresses found in the file.")
        return

    with open(output_file, "w", encoding="utf-8") as f:
        for email in emails:
            f.write(email + "\n")

    print(f"Found {len(emails)} unique email address(es).")
    print(f"Saved to '{output_file}'.")
    for email in emails:
        print(f"  - {email}")


def main():
    if len(sys.argv) >= 2:
        input_file = sys.argv[1]
    else:
        input_file = input("Enter path to the .txt file to scan: ").strip()

    output_file = "extracted_emails.txt"
    extract_emails(input_file, output_file)


if __name__ == "__main__":
    main()
