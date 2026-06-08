def main():
    text = "Hello world! This is a test text. Hello again. Text for word frequency count. Hello hello test test test."

    print("=== Input text ===")
    print(text)
    print()

    import string
    text_lower = text.lower()
    for ch in string.punctuation:
        text_lower = text_lower.replace(ch, " ")
    
    words = text_lower.split()
    
    freq = {}
    for word in words:
        if word:
            if word in freq:
                freq[word] += 1
            else:
                freq[word] = 1
    
    print("=== Frequency dictionary (sorted by key) ===")
    for word in sorted(freq.keys()):
        print(f"{word:12} : {freq[word]}")
    print()
    
    print("=== Top words (by frequency) ===")
    sorted_by_freq = sorted(freq.items(), key=lambda x: x[1], reverse=True)
    for word, count in sorted_by_freq[:5]:
        print(f"{word:12} : {count}")
    print()
    
    def safe_get_frequency(d, key):
        return d.get(key, 0)
    
    print("=== Safe frequency get ===")
    print("Frequency of 'hello':", safe_get_frequency(freq, "hello"))
    print("Frequency of 'unknown':", safe_get_frequency(freq, "unknown"))
    print()
    
    min_freq = 2
    filtered = {w: c for w, c in freq.items() if c >= min_freq}
    
    print(f"=== Filtered dictionary (freq >= {min_freq}) ===")
    for word in sorted(filtered.keys()):
        print(f"{word:12} : {filtered[word]}")
    print()

    print("=== Saving to file ===")
    with open("frequency.txt", "w", encoding="utf-8") as f:
        f.write("Word          Frequency\n")
        f.write("="*25 + "\n")
        for word in sorted(freq.keys()):
            f.write(f"{word:12} {freq[word]:6}\n")
    print("Saved to frequency.txt")


if __name__ == "__main__":
    main()