
CONTRADICTIONS = [
    (
        "engine_running",
        "engine_does_not_start",
        "The engine cannot be reported as running and unable to start at the same time."
    ),
    (
        "engine_running",
        "engine_does_not_crank",
        "A running engine cannot simultaneously be reported as not cranking."
    )
]


def check_consistency(facts):
    conflicts = []

    for fact_a, fact_b, explanation in CONTRADICTIONS:
        if fact_a in facts and fact_b in facts:
            conflicts.append({
                "facts": [fact_a, fact_b],
                "explanation": explanation
            })

    return {
        "is_consistent": len(conflicts) == 0,
        "conflicts": conflicts
    }
