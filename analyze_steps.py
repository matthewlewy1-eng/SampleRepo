# analyze_steps.py
# ---------------------------------------------------------------------------
# A tiny taste of DATA + AUTOMATION: read a file full of daily step counts,
# then calculate some statistics automatically instead of by hand.
#
# Run it from a terminal that's open in this folder:
#     python analyze_steps.py
# ---------------------------------------------------------------------------

# "import" pulls in extra tools. "csv" comes built into Python and knows how to
# read spreadsheet-style files (CSV = Comma-Separated Values).
import csv

# --- Step 1: read the data out of the file ---------------------------------
# A LIST is an ordered collection of items. We start with two empty lists and
# fill them up as we read the file.
days = []
step_counts = []

# "with open(...)" opens the file and automatically closes it when we're done.
with open("data/steps.csv") as file:
    reader = csv.DictReader(file)      # reads each row as a labeled record
    for row in reader:                 # a LOOP: repeat once per row in the file
        days.append(row["day"])                 # remember this row's day name
        step_counts.append(int(row["steps"]))   # int() turns the text "5400" into the number 5400

# --- Step 2: do the math ----------------------------------------------------
total = sum(step_counts)                 # sum() adds up every number in the list
average = total / len(step_counts)       # len() counts how many items there are
most = max(step_counts)                  # max() finds the biggest number
best_day = days[step_counts.index(most)] # which day had that biggest number?

# --- Step 3: show the results ----------------------------------------------
# The :, adds thousands separators (12000 -> 12,000).
# The :,.0f means "thousands separators, rounded to 0 decimal places".
print(f"You walked {total:,} steps this week.")
print(f"That's an average of {average:,.0f} steps per day.")
print(f"Your best day was {best_day} with {most:,} steps.")

# Try it yourself: open data/steps.csv, change a number or add another day,
# save it, then run this program again. The results update automatically —
# that's the "automation" idea in miniature.
