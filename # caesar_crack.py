# caesar_crack.py
import string
from collections import Counter

ALPH_LOWER = string.ascii_lowercase
ALPH_UPPER = string.ascii_uppercase

def caesar_shift(text, shift):
    out = []
    for ch in text:
        if ch.isupper():
            out.append(ALPH_UPPER[(ALPH_UPPER.index(ch) + shift) % 26])
        elif ch.islower():
            out.append(ALPH_LOWER[(ALPH_LOWER.index(ch) + shift) % 26])
        else:
            out.append(ch)
    return ''.join(out)

def brute_force_all(ciphertext):
    results = []
    for s in range(26):
        plaintext = caesar_shift(ciphertext, s)
        results.append((s, plaintext))
    return results

def score_text_by_common_letters(text):
    # very simple heuristic: count common English letters/words
    text_lower = text.lower()
    score = 0
    common_words = [' the ', ' and ', ' of ', ' to ', ' is ', ' that ', 'this', 'quick', 'fox']
    for w in common_words:
        if w in text_lower:
            score += 10
    # + favor for frequent english letters
    freq = Counter([c for c in text_lower if c.isalpha()])
    for ch, val in freq.items():
        if ch in 'etaoinshr':
            score += val
    return score

def guess_by_scoring(ciphertext):
    candidates = brute_force_all(ciphertext)
    scored = [(s, t, score_text_by_common_letters(t)) for s,t in candidates]
    scored.sort(key=lambda x: x[2], reverse=True)
    return scored

if __name__ == "__main__":
    cipher = "Hvs Eiwqy Pfckb Tcl Xiadg Cjsf Hvs Zonm Rcu."
    print("Ciphertext:", cipher)
    print("\nBrute-force outputs (shift -> plaintext):\n")
    for s, pt in brute_force_all(cipher):
        print(f"{s:2d}: {pt}")

    print("\nTop guesses by simple scoring:")
    for s, pt, sc in guess_by_scoring(cipher)[:5]:
        print(f"shift={s:2d}, score={sc:3d} -> {pt}")

    # If you want the "best" pick automatically:
    best_shift, best_plain, best_score = guess_by_scoring(cipher)[0]
    print("\nBest automatic guess:")
    print("Shift:", best_shift)
    print("Plaintext:", best_plain)