import time
import random

SENTENCES = [
    "The quick brown fox jumps over the lazy dog",
    "Python is a great programming language for beginners",
    "Practice makes perfect when learning to code",
    "Every expert was once a beginner",
    "Keep coding and never give up",
]

def test():
    sentence = random.choice(SENTENCES)
    print("\nType this sentence:")
    print(f"  {sentence}")
    input("\nPress Enter when ready...")
    start = time.time()
    typed = input("> ")
    elapsed = time.time() - start

    words = len(sentence.split())
    wpm   = int((words / elapsed) * 60)
    correct = typed.strip() == sentence

    print(f"\nTime    : {elapsed:.2f} seconds")
    print(f"Speed   : {wpm} WPM")
    print(f"Correct : {'Yes!' if correct else 'No, check your spelling.'}")

if __name__ == "__main__":
    print("Typing Speed Test")
    print("-" * 30)
    while True:
        test()
        again = input("\nTry again? (y/n): ").strip().lower()
        if again != "y":
            break
