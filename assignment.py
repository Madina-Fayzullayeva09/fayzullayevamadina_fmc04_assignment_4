import json
from math import floor

def parse_line(line):
    line = line.rstrip("\n")
    parts = line.split(",")
    if len(parts) != 2:
        raise ValueError("expected 2 values")
    name = parts[0].strip()
    hours_str = parts[1].strip()
    if not hours_str.isdigit():
        raise ValueError("hours must be a whole number")
    hours = int(hours_str)
    if hours < 1 or hours > 12:
        raise ValueError("hours must be from 1 to 12")
    return (name, hours)

def meals_earned(hours):
    return floor(hours / 4)

def load_totals(filename):
    try:
        with open(filename, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return {}

totals = load_totals("totals.json")
lines = []
found = True
try:
    with open("today.csv", "r") as f:
        f.readline()
        for line in f:
            lines.append(line)
except FileNotFoundError:
    print("File today.csv not found")
    found = False
if found:
    accepted = 0
    rejected = 0
    today_hours = 0
    errors = []
    for line_num, line in enumerate(lines, start=2):
        if line.strip() == "":
            continue
        try:
            volunteer, hours = parse_line(line)
            totals[volunteer] = totals.get(volunteer, 0) + hours
            today_hours += hours
            accepted += 1
        except ValueError as error:
            rejected += 1
            errors.append(f"line {line_num}: {error}")

    with open("errors.txt", "w") as f:
        for err in errors:
            f.write(err + "\n")

    with open("totals.json", "w") as f:
        json.dump(totals, f, indent=2)

    with open("history.txt", "a") as f:
        f.write(f"{accepted} accepted, {rejected} rejected, {today_hours} hours\n")

    print(f"Accepted shifts: {accepted}")
    print(f"Rejected shifts: {rejected}")
    print(f"Hours today: {today_hours}")
    print(f"Free meals earned: {meals_earned(today_hours)}")

    if len(totals) == 0:
        print("Totals: none")
    else:
        print("Totals:")
        for name, hrs in totals.items():
            print(f"  {name}: {hrs}")
        top_name = None
        top_hours = None
        for name, hrs in totals.items():
            if top_hours is None or hrs > top_hours:
                top_name = name
                top_hours = hrs

        print(f"Top volunteer: {top_name} ({top_hours} hours)")