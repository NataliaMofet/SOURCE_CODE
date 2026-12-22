def caesar_decrypt(text, shift):
    result = ""
    for ch in text:
        if ch.isupper():
            result += chr((ord(ch) - ord('A') - shift) % 26 + ord('A'))
        elif ch.islower():
            result += chr((ord(ch) - ord('a') - shift) % 26 + ord('a'))
        else:
            result += ch
    return result


def brute_force(text):
    for shift in range(1, 26):
        print(shift, caesar_decrypt(text, shift))


COMMON = ["THE", "AND", "IS", "TO", "OF", "YOU", "YOUR",
          "THAT", "IN", "IT", "NOT", "WITH"]


def crack(text):
    best_shift, best_score = 0, -1
    for shift in range(26):
        words = caesar_decrypt(text, shift).upper().split()
        score = sum(w.strip(".,!?") in COMMON for w in words)
        if score > best_score:
            best_shift, best_score = shift, score
    return best_shift, caesar_decrypt(text, best_shift)


secret = "Ulcly zohyl fvby whzzdvyk dpao hufvul, uva lclu fvby ilza mypluk."
brute_force(secret)
print(crack(secret))
# (7, 'Never share your password with anyone, not even your best friend.')