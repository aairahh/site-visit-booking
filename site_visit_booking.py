"""Site visit booking demo: book a free slot, or offer other times.

The steps match workflow.json. The busy times are made up and stand in for a
calendar. Visits start on the hour, from 10:00 to 17:00.
"""
import re

FIRST_HOUR, LAST_HOUR = 10, 17
BUSY = ["2027-01-09T11:00", "2027-01-09T12:00"]

# Made-up requests: name, slot asked for
REQUESTS = [
    ("Asha Demo", "2027-01-09T11:00"),
    ("Ravi Demo", "2027-01-09T15:00"),
    ("Meera Demo", "2027-01-09T21:00"),
    ("Kabir Demo", "Saturday"),
    ("Tara Demo", "2027-01-09T15:00"),
]


def free_slots(day, taken):
    """List the open slots on one day."""
    slots = [f"{day}T{hour:02d}:00" for hour in range(FIRST_HOUR, LAST_HOUR + 1)]
    return [slot for slot in slots if slot not in taken]


def check_request(slot, taken):
    """Return (booked, problem, other times). A booked slot is added to taken."""
    match = re.fullmatch(r"(\d{4}-\d{2}-\d{2})T(\d{2}):00", slot)
    if not match:
        return False, "date or time not understood", []
    day, hour = match[1], int(match[2])
    free = free_slots(day, taken)
    if slot in free:
        taken.add(slot)  # the next person cannot take the same slot
        return True, None, []
    if FIRST_HOUR <= hour <= LAST_HOUR:
        problem = "slot is taken"
    else:
        problem = "outside visiting hours"
    return False, problem, free[:3]


def message_for(slot, booked, problem, options):
    """Write the message that the person receives."""
    if booked:
        return f"Your visit is booked for {slot.replace('T', ' at ')}."
    if options:
        times = ", ".join(option.replace("T", " at ") for option in options)
        return f"That time does not work: {problem}. Free times: {times}."
    return "Please send a date and a time, for example 9 January at 3 pm."


def run(requests, busy):
    """Handle the requests in order and return one row for each."""
    taken = set(busy)
    rows = []
    for name, slot in requests:
        booked, problem, options = check_request(slot, taken)
        rows.append({
            "name": name,
            "slot": slot,
            "booked": booked,
            "problem": problem,
            "options": options,
            "message": message_for(slot, booked, problem, options),
        })
    return rows


if __name__ == "__main__":
    for row in run(REQUESTS, BUSY):
        print(f"{row['name']:<12}{'booked' if row['booked'] else 'not booked':<12}{row['message']}")
