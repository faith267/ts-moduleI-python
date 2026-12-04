 import csv
import statistics
import sys


def main():
    filename = get_filename()
    students = load_students(filename)
    if not students:
        sys.exit("No valid student records found")
    print_summary(students)
    write_report(students, "report.txt")


def get_filename():
    if len(sys.argv) < 2:
        sys.exit("Too few command-line arguments")
    elif len(sys.argv) > 2:
        sys.exit("Too many command-line arguments")
    filename = sys.argv[1]
    if not filename.endswith(".csv"):
        sys.exit("Not a CSV file")
    return filename


def load_students(filename):
    students = []
    try:
        with open(filename, "r", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            for row in reader:
                name = row.get("name", "").strip()
                raw_score = row.get("score", "").strip()
                try:
                    score = int(float(raw_score))
                    students.append({
                        "name": name,
                        "course": row.get("course", "").strip(),
                        "score": score,
                        "grade": letter(score),
                    })
                except ValueError:
                    print(f'Skipping {name}: score "{raw_score}" is not a number')
    except FileNotFoundError:
        sys.exit("File does not exist")
    return students


def letter(score):
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    else:
        return "F"


def print_summary(students):
    scores = [s["score"] for s in students]
    highest = max(students, key=lambda s: s["score"])
    lowest = min(students, key=lambda s: s["score"])

    print(f"Students: {len(students)}")
    print(f"Mean: {statistics.mean(scores):.1f}")
    print(f"Median: {statistics.median(scores):.1f}")
    print(f"Highest: {highest['name']} ({highest['score']})")
    print(f"Lowest: {lowest['name']} ({lowest['score']})")


def write_report(students, output_file):
    sorted_students = sorted(students, key=lambda s: s["score"], reverse=True)
    with open(output_file, "w", encoding="utf-8") as file:
        for s in sorted_students:
            file.write(f"{s['name']},{s['score']},{s['grade']}\n")
    print(f"Report saved to {output_file}")


if __name__ == "__main__":
    main()
