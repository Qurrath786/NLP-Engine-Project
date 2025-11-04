# cfg_command_parser.py
from typing import List, Tuple, Optional

# Grammar (informal):
# COMMAND -> ACTION OBJECT [LOCATION]
# ACTION -> "turn" "on" | "turn" "off" | "switch" "on" | "switch" "off" | "open" | "close"
# OBJECT -> "the"? ITEM
# ITEM -> light | fan | door | window | heater | tv
# LOCATION -> "in" "the" ROOM
# ROOM -> living room | bedroom | kitchen | bathroom | study

ACTIONS = [
    ["turn","on"], ["turn","off"], ["switch","on"], ["switch","off"],
    ["open"], ["close"], ["start"], ["stop"]
]
ITEMS = {"light","lights","fan","heater","air","conditioner","tv","television","door","window","alarm"}
ROOMS = {("living","room"), ("bedroom",), ("kitchen",), ("bathroom",), ("study",)}

def tokenize(s: str) -> List[str]:
    return [w for w in s.lower().split() if w.strip()]

def match_action(tokens: List[str], i=0) -> Optional[Tuple[List[str], int]]:
    for act in ACTIONS:
        L = len(act)
        if tokens[i:i+L] == act:
            return act, i+L
    return None

def match_item(tokens: List[str], i=0) -> Optional[Tuple[str,int]]:
    # try 2-word items like 'living room' for rooms, but here items are single tokens
    if i < len(tokens) and tokens[i] in ITEMS:
        return tokens[i], i+1
    return None

def match_location(tokens: List[str], i=0) -> Optional[Tuple[str,int]]:
    # expect "in the <room>" or "in <room>"
    if i < len(tokens) and tokens[i] == "in":
        j = i+1
        if j < len(tokens) and tokens[j] == "the":
            j += 1
        # try to match known room tokens (one or two words)
        for room in ROOMS:
            L = len(room)
            if tokens[j:j+L] == list(room):
                return " ".join(room), j+L
    return None

def parse_command(s: str):
    tokens = tokenize(s)
    if not tokens:
        return False, None
    res = match_action(tokens, 0)
    if not res:
        return False, None
    action, pos = res
    # optionally allow "the"
    if pos < len(tokens) and tokens[pos] == "the":
        pos += 1
    item_res = match_item(tokens, pos)
    if not item_res:
        return False, None
    item, pos = item_res
    loc_res = match_location(tokens, pos)
    location = None
    if loc_res:
        location, pos = loc_res
    # successful parse only if all tokens consumed
    if pos != len(tokens):
        return False, None
    return True, {"action":" ".join(action), "item":item, "location":location}

if __name__ == "__main__":
    tests = [
        "turn on the light",
        "switch off fan",
        "open the door in the living room",
        "turn light on",   # will fail here (we didn't implement that reorder)
        "start the television",
        "please open the door"
    ]
    for t in tests:
        valid, payload = parse_command(t)
        print(t, "=>", "VALID" if valid else "INVALID", payload)
