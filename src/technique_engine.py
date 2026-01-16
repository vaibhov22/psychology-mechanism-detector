def technique_engine(actions):
    responses = []

    for action in actions:
        if action == "interrupt_rumination":
            responses.append(
                "Notice the thought looping right now. Gently label it as 'rumination' and bring your attention to one physical sensation you can feel."
            )

        elif action == "self_compassion":
            responses.append(
                "Try speaking to yourself as you would to a close friend. What would you say to someone you care about in this situation?"
            )

        elif action == "reframe_catastrophe":
            responses.append(
                "Ask yourself: what is the most likely outcome, not the worst one? What evidence supports that?"
            )

        elif action == "uncertainty_tolerance":
            responses.append(
                "Allow the uncertainty to be present without trying to resolve it. Notice that discomfort can exist without immediate action."
            )

    return responses
