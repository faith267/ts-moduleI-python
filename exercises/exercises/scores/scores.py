
import csv
import statistics
import sys


def main():
    filename = sys.argv[1] if len(sys.argv) > 1 else "scores.csv"
    scores = []

    try:
        with open(filename, "r", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            for row in reader:
                try:
                    scores.append(float(row["score"]))
                except (ValueError, KeyError, TypeError):
                    continue
    except FileNotFoundError:
        sys.exit("File does not exist")

    if not scores:
        sys.exit("No valid scores found")

    print(f"Count: {len(scores)}")
    print(f"Mean: {statistics.mean(scores):.1f}")
    print(f"Highest: {max(scores):.0f}")
    print(f"Lowest: {min(scores):.0f}")


if __name__ == "__main__":
    main()
