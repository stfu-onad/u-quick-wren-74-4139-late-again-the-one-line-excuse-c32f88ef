import os

# Drafts weighed: alarm-hostage negotiation (funny, less sayable),
# cat on shoes (cute, common), Maps lied (stock), keys in hand (stock).
# Winner: arrived early -> talked myself into being late. Fresh paradox,
# believable, specific ("twice"), punchline lands on "properly late".
TEXT = (
    "Sorry I'm late — I got here early, panicked it was the wrong "
    "building, and circled it twice until I was properly late."
)

def main():
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
