def generate_wordlist(name, pet, year):
    words = []
    symbols = ["@", "#", "123", "!"]

    leet_map = {
        "a": "4",
        "e": "3",
        "i": "1",
        "o": "0",
        "s": "5"
    }

    base_words = [name, pet, year]

    for word in base_words:
        words.append(word)
        words.append(word.lower())
        words.append(word.upper())

        # Leetspeak conversion
        leet_word = word.lower()
        for k, v in leet_map.items():
            leet_word = leet_word.replace(k, v)
        words.append(leet_word)

        for sym in symbols:
            words.append(word + sym)

        words.append(word + "2026")
        words.append(word + "123")

    return set(words)
