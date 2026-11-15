# Ontario Fire Alarm & Emergency Lighting Checker (OBC 3.2.4.1 / 3.2.7.3)

Checks whether a fire alarm system is required under the 2024 Ontario Building Code Sentence 3.2.4.1.(1) and (4), applies the (4.1)/(5)/(6) exemptions, and reports the emergency-lighting illumination levels and emergency-power duration for the building class under 3.2.7.3/3.2.7.4.

**Live web tool:** https://dust2engineering.github.io/ontario-fire-alarm-emergency-lighting-checker/web/

## How it works

- Sprinklered building? Sentence (1) requires a fire alarm wherever an automatic sprinkler system is installed (13D and under-9-head exceptions noted).
- Not sprinklered throughout? The tool tests all 14 Sentence (4) triggers — occupant-load thresholds by occupancy, storeys, contained use areas, impeded egress zones.
- Emergency lighting: 10 lx average / 1 lx minimum in the 3.2.7.3 spaces; duration 2 h (high buildings), 1 h (Group B, retirement homes, 3.2.2.51./60. buildings), 30 min otherwise.

## Data in this repository

- `fire-alarm-data.json` — the 3.2.4.1 trigger list, exemptions, 3.2.7.3 space list and 3.2.7.4 durations, transcribed from the 2024 Building Code Compendium on ontario.ca, checked 2026-11-15.
- `fire_alarm.py` — command-line checker using the same data.

## Command line

```bash
python3 fire_alarm.py no other licensed150
```

## Worked examples

- [licensed-restaurant-200.md](examples/licensed-restaurant-200.md)
- [sprinklered-office.md](examples/sprinklered-office.md)

## Scope and limits

Preliminary design aid only. It does not replace the current Ontario Building Code, the Canadian Electrical Code or CSA B149.1, or the judgement of the designer of record. Verify all values against the Code in force for your project before submitting drawings for permit.

## About

Maintained by **Dust 2 Engineering Inc.** (Mississauga, Ontario) — building permit drawings
(architectural, HVAC, plumbing, sprinkler, electrical) for restaurants and small commercial
projects across the Greater Toronto Area, stamped by an Ontario P.Eng. Flat rate $3,500–$5,000.

Category: Fire and life safety. More free Ontario code tools: see the full index at
https://github.com/dust2engineering
