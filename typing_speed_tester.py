# typing_speed_tester.py
# A simple CLI typing speed & accuracy tester.
# Usage: python typing_speed_tester.py

import time
import random
SENTENCES = [
    "The quick brown fox jumps over the lazy dog.",
    "Pack my box with five dozen liquor jugs.",
    "Python makes scripting both fun and powerful.",
    "Never stop learning, curiosity fuels progress.",
    "Practice daily to improve your typing speed."
]

def evaluate(reference: str, typed: str):
    ref_words = reference.split()
    typed_words = typed.split()
    correct = sum(1 for rw, tw in zip(ref_words, typed_words) if rw == tw)
    accuracy = correct / max(1, len(ref_words)) * 100
    # calculate character-level accuracy
    matching_chars = sum(1 for a,b in zip(reference, typed) if a==b)
    char_accuracy = matching_chars / max(1, len(reference)) * 100
    return accuracy, round(char_accuracy,2)

def main():
    print("Typing Speed Tester")
    print("-------------------")
    try:
        while True:
            ref = random.choice(SENTENCES)
            print("\nType the following sentence exactly and press Enter:")
            print(ref)
            input("Press Enter when ready...")
            start = time.time()
            typed = input()
            end = time.time()
            elapsed = end - start
            words = len(typed.split())
            wpm = words / max(0.001, elapsed) * 60
            accuracy, char_acc = evaluate(ref, typed)
            print(f"Time: {elapsed:.2f}s  WPM: {wpm:.1f}")
            print(f"Word accuracy: {accuracy:.1f}%  Char accuracy: {char_acc}%")
            cont = input("\nTry again? (y/n): ").strip().lower()
            if cont != 'y':
                print("Goodbye!")
                break
    except (KeyboardInterrupt, EOFError):
        print('\nGoodbye!')

if __name__ == '__main__':
    main()
