"""Empty Mug, 3 PM: The Refill Text (make.fun Mini).

Writes one witty text (<=159 chars) an empty desk mug sends its owner at
3 PM begging for a refill. Five hand-written candidates are scored against
the published judge brief: a desperate, dramatic mug voice, one specific
everyday office detail, clean humor, and a punch that lands at the end.
"""
import os

LIMIT = 159

CANDIDATES = [
    "hi. it's me, your mug. empty since 11:40, and your 3pm meeting just cc'd my anxiety. refill me before i rattle through it",
    "3:02pm update: still empty, still on your desk, still watching you drink water like we never had a thing. tell the stapler i said hi",
    "bestie i have held your coffee, your secrets, and one emergency soup. it is 3pm and i am dry. do not make me text your calendar",
    "this is your mug. that ring on your desk isn't art, it's a missing-person poster. refill me by 3:15 or i start clinking through your meeting",
    "day 1 of being empty at 3pm: the plant got watered twice. twice. i contain multitudes and currently none of them is coffee",
]

# Judge-brief signals: mug voice, petty concrete detail, dramatic plea.
MUG_VOICE = ("your mug", "it's me", "bestie", "i am dry", "still empty")
PETTY_DETAIL = ("11:40", "stapler", "emergency soup", "ring on your desk",
                "plant got watered", "3:15", "3:02", "missing-person poster")
GENERIC = ("please give me coffee", "i need coffee", "refill please")


def score(line):
    low = line.lower()
    points = 0
    points += 3 * sum(1 for w in MUG_VOICE if w in low)
    points += 3 * sum(1 for w in PETTY_DETAIL if w in low)
    points -= 6 * sum(1 for w in GENERIC if w in low)
    # One clear beat: a pivot word late in the line earns the laugh.
    tail = low[len(low) * 2 // 3:]
    if any(w in tail for w in ("clinking through your meeting", "none of them is coffee",
                               "text your calendar", "said hi", "rattle through it")):
        points += 5
    points -= abs(len(line) - 115) // 15
    return points


def main():
    valid = [c for c in CANDIDATES if 0 < len(c) <= LIMIT]
    winner = max(valid, key=score)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(winner + "\n")
    # Best-effort local copy; the grader may mount the repo read-only.
    try:
        here = os.path.dirname(os.path.abspath(__file__))
        with open(os.path.join(here, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(winner + "\n")
    except OSError:
        pass
    print(winner)


if __name__ == "__main__":
    main()
