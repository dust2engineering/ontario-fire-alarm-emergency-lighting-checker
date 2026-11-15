#!/usr/bin/env python3
"""Fire alarm trigger check (OBC 2024, 3.2.4.1) + emergency lighting (3.2.7.3).
Usage: python3 fire_alarm.py SPRINKLERED(yes/no/13d) CLASS(high/groupB/retirement/art51_60/other) TRIGGER...
Triggers: contained impeded storeys4 ol300 ol150af school40 licensed150 f3_75
f2_75 sleep10 f1_25 ol300below treat10 care10
Exemption flags: hotel_direct suites4_direct storage_garage_2292
"""
import json, os, sys

DATA = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "fire-alarm-data.json")))
TRIG = {"contained": "contained use area", "impeded": "impeded egress zone",
        "storeys4": "more than 3 storeys", "ol300": "occupant load more than 300",
        "ol150af": "occupant load more than 150 above/below the first storey",
        "school40": "school/college/child care, occupant load more than 40",
        "licensed150": "licensed beverage establishment or restaurant, occupant load more than 150",
        "f3_75": "F3 occupant load more than 75 above/below first storey",
        "f2_75": "F2 occupant load more than 75 above/below first storey",
        "sleep10": "residential sleeping accommodation for more than 10 persons",
        "f1_25": "F1 occupant load more than 25",
        "ol300below": "occupant load more than 300 below an open-air seating area",
        "treat10": "care and treatment occupancy, more than 10 persons",
        "care10": "care occupancy, more than 10 persons"}
EXEMPT = {"hotel_direct", "suites4_direct", "storage_garage_2292"}

def main():
    if len(sys.argv) < 3:
        print(__doc__); return
    spr, cls, flags = sys.argv[1], sys.argv[2], set(sys.argv[3:])
    required, why = False, []
    if spr == "yes":
        required = True; why.append("3.2.4.1.(1): an automatic sprinkler system is installed")
    elif spr == "13d":
        why.append("NFPA 13D sprinkler exception in 3.2.4.1.(2) noted; unsprinklered-building triggers still checked")
    hit = flags & set(TRIG)
    for h in sorted(hit):
        required = True; why.append(f"3.2.4.1.(4): {TRIG[h]}")
    ex = flags & EXEMPT
    if ex and spr == "no":
        required = False; why.append(f"Exemption applies ({', '.join(sorted(ex))}) — see fire-alarm-data.json")
    print("FIRE ALARM REQUIRED:" if required else "FIRE ALARM NOT REQUIRED by 3.2.4.1 on these facts:")
    for w in why: print(" -", w)
    if not why: print(" - no 3.2.4.1.(4) trigger present and no sprinkler system")
    print("Emergency lighting (3.2.7.3): average >= 10 lx, minimum >= 1 lx, in the listed spaces.")
    print("Emergency power duration for this building class:", DATA["durations_3_2_7_4"].get(cls, "unknown class"))
    print("If a fire alarm is required in any portion, one system serves the whole building (3.2.4.2).")

if __name__ == "__main__":
    main()
