
from engine.inference_engine import forward_chain
from engine.explanation import explain_results
from engine.consistency import check_consistency


SYMPTOMS = {
    "engine_does_not_start": "Does the engine fail to start?",
    "lights_are_dim": "Are the vehicle lights dim?",
    "clicking_sound": "Do you hear a clicking sound when starting?",
    "engine_does_not_crank": "Does the engine fail to crank?",
    "fuel_gauge_empty": "Does the fuel gauge show empty?",
    "engine_overheating": "Is the engine overheating?",
    "temperature_warning": "Is the temperature warning light on?",
    "battery_warning_light": "Is the battery warning light on?",
    "engine_running": "Is the engine currently running?",
    "engine_misfires": "Does the engine misfire?",
    "rough_idle": "Does the engine idle roughly?",
    "low_tire_pressure_warning": "Is the tire pressure warning on?",
    "brake_warning_light": "Is the brake warning light on?",
    "low_brake_fluid": "Is the brake fluid level low?",
    "engine_loses_power": "Does the engine lose power?",
    "check_engine_light": "Is the check engine light on?",
    "exhaust_smoke_black": "Is black smoke coming from the exhaust?",
    "high_fuel_consumption": "Is fuel consumption unusually high?",
    "steering_is_heavy": "Is the steering unusually heavy?",
    "power_steering_warning": "Is the power steering warning on?",
    "engine_stalls": "Does the engine stall unexpectedly?",
    "abs_warning_light": "Is the ABS warning light on?",
    "brake_pedal_pulsation": "Does the brake pedal behave unusually?",
    "oil_pressure_warning": "Is the oil pressure warning light on?",
    "engine_hard_to_start": "Is the engine difficult to start?",
    "cold_weather": "Is the weather very cold?",
    "ac_not_cooling": "Is the air conditioning failing to cool?",
    "blower_fan_running": "Is the cabin blower fan running?",
    "coolant_leak": "Is there a visible coolant leak?",
    "tire_vibration": "Is there noticeable tire or wheel vibration?",
    "vibration_at_high_speed": "Does vibration occur at high speed?",
    "brake_squealing": "Do the brakes produce a squealing sound?",
    "brake_noise": "Do you hear unusual noise when braking?"
}


def collect_symptoms():
    facts = []

    print("\nPlease answer the following questions.")
    print("Enter Y for Yes or N for No.\n")

    for fact, question in SYMPTOMS.items():

        while True:
            answer = input(question + " (Y/N): ").strip().lower()

            if answer in ["y", "yes"]:
                facts.append(fact)
                break

            elif answer in ["n", "no"]:
                break

            else:
                print("Invalid input. Please enter Y or N.")

    return facts


def main():

    print("=" * 45)
    print("          AUTOEXPERT AI")
    print("   CAR TROUBLESHOOTING EXPERT SYSTEM")
    print("=" * 45)

    initial_facts = collect_symptoms()

    print("\nChecking information consistency...")

    consistency = check_consistency(initial_facts)

    if not consistency["is_consistent"]:

        print("\nCONSISTENCY CHECK FAILED")
        print("Contradictory information detected:")

        for conflict in consistency["conflicts"]:
            print("-", conflict["explanation"])

        print("\nPlease review your answers.")
        return

    print("Consistency check: PASSED")

    print("\nAnalyzing vehicle symptoms...")

    result = forward_chain(initial_facts)


    explain_results(result)


if __name__ == "__main__":
    main()
