


**Author:**  faith isaac
**Course:** Python for Data Science (Module 01)

---

## Exercises (`exercises/`)

1. **`exercises/indoor/indoor.py`** — Prompts the user for text and outputs it in all lowercase letters.
   * Run: `python exercises/indoor/indoor.py`
2. **`exercises/tip/tip.py`** — Calculates a meal tip from dollar and percentage inputs, formatted to two decimal places.
   * Run: `python exercises/tip/tip.py`
3. **`exercises/bank/bank.py`** — Outputs `$0` if a greeting starts with "hello", `$20` if it starts with "h", and `$100` otherwise.
   * Run: `python exercises/bank/bank.py`
4. **`exercises/coke/coke.py`** — Simulates a 50-cent vending machine accepting `25`, `10`, and `5` cent coins and outputs change owed.
   * Run: `python exercises/coke/coke.py`
5. **`exercises/fuel/fuel.py`** — Converts a valid fraction (`X/Y`) into a fuel gauge percentage (`E`, `F`, or `XX%`).
   * Run: `python exercises/fuel/fuel.py`
6. **`exercises/lines/lines.py`** — Counts lines of Python code in a given `.py` file, excluding blank lines and `#` comments.
   * Run: `python exercises/lines/lines.py <filename.py>`
7. **`exercises/scores/scores.py`** — Reads student scores from `scores.csv`, skips invalid values, and prints count, mean, highest, and lowest scores.
   * Run: `python exercises/scores/scores.py exercises/scores/scores.csv`

---

## Final Project: Student Gradebook (`gradebook/`)

* **`gradebook/gradebook.py`** — Reads student records from a CSV file passed via the command line, skips invalid scores with a warning, prints class summary statistics (count, mean, median, highest, lowest), and writes a sorted grade report to `report.txt`.
  * Run: `python gradebook/gradebook.py gradebook/students.csv`
* **`gradebook/students.csv`** — Input dataset containing student names, courses, and scores.
* **`gradebook/report.txt`** — Generated output listing valid students sorted from highest to lowest score alongside their letter grades (`A`–`F`).
