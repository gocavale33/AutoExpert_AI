def explain_results(result):

    print("\n========================================")
    print("             AUTOEXPERT AI")
    print("       CAR TROUBLESHOOTING SYSTEM")
    print("========================================")

    print("\nDIAGNOSIS RESULTS")

    if not result["trace"]:
        print("No matching diagnosis rules were found.")
        print("More information or professional inspection may be needed.")
        return

    conclusions = list(dict.fromkeys(
        step["conclusion"] for step in result["trace"]
    ))

    print("\nRules activated:", len(result["trace"]))
    print("Possible issues found:", len(conclusions))

    print("\n---------- RULE EXPLANATIONS ----------")

    for step in result["trace"]:
        print("\nRule:", step["rule_id"])
        print("IF:", " AND ".join(step["conditions"]))
        print("THEN:", step["conclusion"])
        print("Explanation:", step["explanation"])

    print("\n=============== SUMMARY ===============")

    for conclusion in conclusions:
        print("- Possible issue:", conclusion)

    print("\n========================================")
    print("Note: These are preliminary suggestions,")
    print("not confirmed diagnoses.")
    print("========================================")
