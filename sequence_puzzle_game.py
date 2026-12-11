#!/usr/bin/env python3
"""Sequence Puzzle Game — guess the next number in the sequence.

Each round shows a number sequence built from a hidden rule
(arithmetic, geometric, squares, cubes, Fibonacci, primes,
triangular numbers, powers of 2, alternating rules...). Spot the
pattern and type the next term. Great IQ-test style brain training.
"""
import random
import sys

SEQUENCES = [
    ("Arithmetic (+3)", [2, 5, 8, 11, 14], 17),
    ("Arithmetic (-4)", [40, 36, 32, 28, 24], 20),
    ("Geometric (x2)", [3, 6, 12, 24, 48], 96),
    ("Geometric (x3)", [1, 3, 9, 27, 81], 243),
    ("Squares", [1, 4, 9, 16, 25], 36),
    ("Cubes", [1, 8, 27, 64, 125], 216),
    ("Fibonacci", [1, 1, 2, 3, 5, 8], 13),
    ("Primes", [2, 3, 5, 7, 11, 13], 17),
    ("Triangular numbers", [1, 3, 6, 10, 15], 21),
    ("Powers of 2", [2, 4, 8, 16, 32], 64),
    ("Powers of 3", [3, 9, 27, 81], 243),
    ("+1, +2, +3, ...", [5, 6, 8, 11, 15], 20),
    ("x2 - 1", [3, 5, 9, 17, 33], 65),
    ("Alternating +5, -2", [10, 15, 13, 18, 16], 21),
    ("Even numbers x2", [2, 4, 8, 14, 22], 32),
    ("Square + 1", [2, 5, 10, 17, 26], 37),
    ("Multiply digits pattern (n^2 - n)", [0, 2, 6, 12, 20], 30),
    ("Double + previous digit sum", [1, 2, 4, 7, 11], 16),
]


def play_round(puzzle, rng=None):
    name, seq, answer = puzzle
    print(f"\nSequence: {', '.join(str(x) for x in seq)}, ?")
    try:
        guess = int(input("What comes next? "))
    except (ValueError, EOFError, KeyboardInterrupt):
        print(f"No valid guess — the answer was {answer} ({name}).")
        return False
    if guess == answer:
        print(f"Correct! The rule was: {name}.")
        return True
    print(f"Not quite — the answer was {answer} ({name}).")
    return False


def demo():
    print("--- Sequence Puzzle Game: 5 sample puzzles ---")
    for name, seq, answer in SEQUENCES[:5]:
        print(f"{', '.join(str(x) for x in seq)}, ?  ->  {answer}   ({name})")
    print(f"\nTotal puzzles in the bank: {len(SEQUENCES)}")


def main():
    if len(sys.argv) > 1 and sys.argv[1] == "demo":
        demo()
        return
    rng = random.Random()
    print("=== Sequence Puzzle Game ===")
    print("Spot the pattern, guess the next number. Type 'q' to quit.")
    score, total = 0, 0
    puzzles = SEQUENCES[:]
    rng.shuffle(puzzles)
    for puzzle in puzzles:
        total += 1
        if play_round(puzzle):
            score += 1
        print(f"Score: {score}/{total}")
        try:
            again = input("Next puzzle? (Enter = yes, q = quit): ").strip().lower()
        except (EOFError, KeyboardInterrupt):
            break
        if again == "q":
            break
    print(f"\nFinal score: {score}/{total}. Thanks for playing!")


if __name__ == "__main__":
    main()
