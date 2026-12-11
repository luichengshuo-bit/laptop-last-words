"""make.fun bounty entry: "The Funniest One-Line Thing Your Laptop Said Before Dying"

Joke Construction:
Combines the hardware failure trope (burning circuits/electrical short)
with the classic human idiom for smelling burnt toast during a stroke/malfunction,
translated directly into a bewildered, dying laptop's final sensory experience.
"""

import os

SENTENCE = "I can smell electricity and it smells like toast."


def main():
    output_dir = "/output"
    file_name = "entry.txt"

    target_dir = output_dir
    try:
        os.makedirs(target_dir, exist_ok=True)
        test_path = os.path.join(target_dir, "test_write.tmp")
        with open(test_path, "w", encoding="utf-8") as f:
            f.write("test")
        os.remove(test_path)
    except (OSError, PermissionError):
        target_dir = "."

    file_path = os.path.join(target_dir, file_name)
    with open(file_path, "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
