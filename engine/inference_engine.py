
from knowledge_base.rules import RULES


def forward_chain(initial_facts):
    facts = set(initial_facts)
    fired_rules = []
    trace = []

    changed = True

    while changed:
        changed = False

        for rule in RULES:
            rule_id = rule["id"]

            # Do not execute the same rule twice
            if rule_id in fired_rules:
                continue

            # Check whether all conditions are satisfied
            if all(condition in facts for condition in rule["conditions"]):

                conclusion = rule["conclusion"]

                # Add the new conclusion
                facts.add(conclusion)
                fired_rules.append(rule_id)

                # Save reasoning explanation
                trace.append({
                    "rule_id": rule_id,
                    "conditions": rule["conditions"],
                    "conclusion": conclusion,
                    "explanation": rule["explanation"]
                })

                changed = True

    return {
        "facts": facts,
        "fired_rules": fired_rules,
        "trace": trace
    }
