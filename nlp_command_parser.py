# nlp_command_parser.py
import re

# Define lists of words we support
ACTIONS = [
    r"turn on", r"turn off", r"switch on", r"switch off",
    r"open", r"close", r"start", r"stop"
]
OBJECTS = [
    r"light", r"lights", r"fan", r"heater", r"air conditioner",
    r"tv", r"television", r"door", r"window", r"alarm"
]
ROOMS = [
    r"in the living room", r"in the bedroom", r"in the kitchen",
    r"in the bathroom", r"in the hall", r"in the study"
]

# Build regex for commands:
# pattern examples:
#   "turn on the light"
#   "switch off fan"
#   "open the door in the living room"
ACTION_RE = r"(?:{})".format("|".join(ACTIONS))
OBJECT_RE = r"(?:the\s+)?(?:{})".format("|".join(OBJECTS))
ROOM_RE = r"(?:\s+(?:{})\s*)?".format("|".join(ROOMS))

FULL_PATTERN = re.compile(rf"^\s*{ACTION_RE}\s+{OBJECT_RE}{ROOM_RE}\s*$", flags=re.IGNORECASE)

def parse_command(text: str):
    """Return (is_valid, action, obj, location)"""
    m = FULL_PATTERN.match(text)
    if not m:
        return False, None, None, None

    # identify which action/object matched
    txt = text.lower()
    action = next((a for a in ACTIONS if a in txt), None)
    obj = next((o for o in OBJECTS if o in txt), None)
    location = next((r for r in ROOMS if r in txt), None)
    # Clean strings for output
    return True, (action or "").strip(), (obj or "").strip(), (location or "").strip()

# Quick demo
if __name__ == "__main__":
    tests = [
        "Turn on the light",
        "switch off fan",
        "open the door in the living room",
        "start the air conditioner",
        "please turn on the light",      # invalid (not in grammar)
        "turn the light on",             # invalid for this simple grammar
        "activate heater",               # invalid (word not listed)
        "close window in the kitchen"
    ]

    for t in tests:
        valid, action, obj, loc = parse_command(t)
        print(f"Input: {t!r}")
        if valid:
            print(" -> VALID COMMAND")
            print("    action:", action)
            print("    object:", obj)
            print("    location:", loc)
        else:
            print(" -> INVALID COMMAND")
        print("-" * 40)
