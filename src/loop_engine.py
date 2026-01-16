def loop_engine(mech_probs):
    actions = []

    if mech_probs.get("M6", 0) > 0.7:
        actions.append("interrupt_rumination")

    if mech_probs.get("M10", 0) > 0.7:
        actions.append("self_compassion")

    if mech_probs.get("M2", 0) > 0.6:
        actions.append("reframe_catastrophe")

    if mech_probs.get("M1", 0) > 0.6:
        actions.append("uncertainty_tolerance")

    return actions
