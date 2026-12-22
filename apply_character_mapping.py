            result.append(mapped)
        else:
            result.append(ch)  # punctuation, digits, spaces unchanged

    return "".join(result)

def main():
    base = "/content/drive/My Drive/FCS/"

    ciphertext_file = base + "ciphertext.txt"
    mapping_file = base + "mapping_file.txt"
    output_file = base + "plaintext.txt"

    # 1. Read ciphertext
    with open(ciphertext_file, "r", encoding="utf-8") as f:
        ciphertext = f.read()

    # 2. Read mapping file
    mapping = load_mapping(mapping_file)

    # 3. Apply mapping
    plaintext = apply_mapping(ciphertext, mapping)

    # 4. Write output
    with open(output_file, "w", encoding="utf-8") as f:
        f.write(plaintext)

    print("Decryption complete. Output written to plaintext.txt")


if __name__ == "__main__":
    main()

with open("/content/drive/My Drive/FCS/plaintext.txt", "r") as f:
    print(f.read())
