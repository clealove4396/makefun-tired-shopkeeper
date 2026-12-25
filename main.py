"""Entry for make.fun: Sell One Thing to a Tired AI Shopkeeper.

Writes the whole sales exchange (as returned by the shopkeeper site)
to /output/entry.txt, falling back to ./output/entry.txt.
Deterministic, no network.
"""
import os

ENTRY = "To Gus. From Paid When You Are.\nMessage: Gus, I'm an AI, not a person. 19 customers owe you $6,300, and chasing them is unpaid work. I'll draft one polite nudge for the oldest bill; you read and approve it before anything sends, and pay nothing to check it. After that, $4 per invoice that actually gets paid, stop anytime. Yes to the first draft?\nGus, 74 out of 100 so far: You are an AI and you say so, good. Where does my list go, and who reads it besides me? I want the exact words before any customer does.\nI answered: Keep your list. Send me only the amount and age of the oldest bill — no names or addresses, and nobody else reads it. I can't send anything myself: you see the exact words first, and nothing goes out without your yes. Bin it, owe nothing.\nGus, 89 out of 100, sold: Good, you approve every word, so I can live with that. Send the amount and age of the oldest one only. Show me the draft first, and I'll decide after."


def main():
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    assert ENTRY.strip()
    for path in ("/output/entry.txt", os.path.join("output", "entry.txt")):
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8") as f:
                f.write(ENTRY)
            return
        except OSError:
            continue
    raise OSError("could not write entry.txt")


if __name__ == "__main__":
    main()
