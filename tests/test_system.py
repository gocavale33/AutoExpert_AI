from engine.inference_engine import forward_chain
from engine.consistency import check_consistency


def test_complete_battery_diagnosis():
    facts = [
        "engine_does_not_start",
        "lights_are_dim"
    ]

    consistency = check_consistency(facts)
    assert consistency["is_consistent"] is True

    result = forward_chain(facts)

    assert "R01" in result["fired_rules"]
    assert "battery_problem" in result["facts"]


def test_multiple_diagnoses():
    facts = [
        "engine_does_not_start",
        "lights_are_dim",
        "fuel_gauge_empty"
    ]

    result = forward_chain(facts)

    assert "battery_problem" in result["facts"]
    assert "fuel_shortage" in result["facts"]


def test_inconsistent_information_stops_diagnosis():
    facts = [
        "engine_running",
        "engine_does_not_start"
    ]

    consistency = check_consistency(facts)

    assert consistency["is_consistent"] is False

from engine.explanation import explain_results


def test_explanation_displays_rule_and_summary(capsys):
    result = forward_chain(["engine_does_not_start", "lights_are_dim"])
    explain_results(result)

    output = capsys.readouterr().out

    assert "Rule: R01" in output
    assert "battery_problem" in output


def test_explanation_deduplicates_summary(capsys):
    result = forward_chain([
        "battery_warning_light",
        "engine_running",
        "lights_are_dim"
    ])
    explain_results(result)

    output = capsys.readouterr().out

    assert "Rule: R05" in output
    assert "Rule: R17" in output
    assert output.count("- Possible issue: charging_system_problem") == 1


def test_explanation_no_matching_rules(capsys):
    result = forward_chain(["unknown_symptom"])
    explain_results(result)

    output = capsys.readouterr().out

    assert "No matching diagnosis rules were found." in output
