
from collections import Counter
import string
from google.colab import drive

def main():
    # Path to the ciphertext file stored in Google Drive
    ciphertext_file = "/content/drive/My Drive/FCS/ciphertext.txt"

    # Read the ciphertext from file
    with open(ciphertext_file, "r", encoding="utf-8") as f:
        text = f.read()

    # Count occurrences of alphabetic characters (A–Z), case-insensitive
    counts = Counter(ch.upper() for ch in text if ch.isalpha())

    # Ensure all letters A–Z are represented in the frequency table
    for letter in string.ascii_uppercase:
        counts.setdefault(letter, 0)

    # Compute the total number of alphabetic characters
    total_letters = sum(counts.values())

    # Sort results by descending frequency, then alphabetically
    sorted_freq = sorted(counts.items(), key=lambda x: (-x[1], x[0]))

    # Output formatted frequency table
    print("LETTER | COUNT | PERCENT")
    print("-------------------------")
    for letter, count in sorted_freq:
        percent = (count / total_letters * 100) if total_letters > 0 else 0
        print(f"{letter:6} | {count:5} | {percent:6.2f}%")

if __name__ == "__main__":
    main()
