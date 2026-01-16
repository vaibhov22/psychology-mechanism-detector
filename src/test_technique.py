from technique_engine import technique_engine

actions = [
    "interrupt_rumination",
    "self_compassion",
    "uncertainty_tolerance"
]

for r in technique_engine(actions):
    print("-", r)
