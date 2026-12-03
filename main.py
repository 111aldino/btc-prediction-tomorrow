import os

TEXT = "BTC closes Dec 6 at $54,380. The -13% capitulation to $51,858 (Fear & Greed 12, lowest since Aug 2024) exhausts sellers; short-covering lifts a relief bounce, capped by supply at the $59,427 prior close. Risk: a break under $50,700 opens $47,000."

assert 1 <= len(TEXT) <= 280 and TEXT.strip()


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
