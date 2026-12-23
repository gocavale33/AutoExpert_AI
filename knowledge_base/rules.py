
RULES = [
    {
        "id": "R01",
        "conditions": ["engine_does_not_start", "lights_are_dim"],
        "conclusion": "battery_problem",
        "explanation": "Dim lights and a non-starting engine may indicate a weak battery."
    },
    {
        "id": "R02",
        "conditions": ["clicking_sound", "engine_does_not_crank"],
        "conclusion": "starter_problem",
        "explanation": "A clicking sound with no engine cranking may indicate a starter problem."
    },
    {
        "id": "R03",
        "conditions": ["fuel_gauge_empty", "engine_does_not_start"],
        "conclusion": "fuel_shortage",
        "explanation": "An empty fuel gauge may explain why the engine does not start."
    },
    {
        "id": "R04",
        "conditions": ["engine_overheating", "temperature_warning"],
        "conclusion": "cooling_system_problem",
        "explanation": "Overheating and a temperature warning may indicate a cooling system problem."
    },
    {
        "id": "R05",
        "conditions": ["battery_warning_light", "engine_running"],
        "conclusion": "charging_system_problem",
        "explanation": "A battery warning light while the engine is running may indicate a charging system problem."
    },
    {
        "id": "R06",
        "conditions": ["engine_misfires", "rough_idle"],
        "conclusion": "ignition_or_fuel_problem",
        "explanation": "Misfires and rough idling may indicate an ignition or fuel delivery issue."
    },
    {
        "id": "R07",
        "conditions": ["low_tire_pressure_warning"],
        "conclusion": "tire_pressure_problem",
        "explanation": "A tire pressure warning indicates that tire pressure should be checked."
    },
    {
        "id": "R08",
        "conditions": ["brake_warning_light", "low_brake_fluid"],
        "conclusion": "brake_system_problem",
        "explanation": "A brake warning light and low brake fluid may indicate a brake system problem."
    },
    {
        "id": "R09",
        "conditions": ["engine_loses_power", "check_engine_light"],
        "conclusion": "engine_performance_problem",
        "explanation": "Power loss and a check engine light may indicate an engine management problem."
    },
    {
        "id": "R10",
        "conditions": ["exhaust_smoke_black", "high_fuel_consumption"],
        "conclusion": "rich_fuel_mixture",
        "explanation": "Black exhaust smoke and high fuel consumption may indicate a rich fuel mixture."
    },
    {
        "id": "R11",
        "conditions": ["steering_is_heavy", "power_steering_warning"],
        "conclusion": "power_steering_problem",
        "explanation": "Heavy steering and a warning light may indicate a power steering problem."
    },
    {
        "id": "R12",
        "conditions": ["engine_stalls", "rough_idle"],
        "conclusion": "idle_control_problem",
        "explanation": "Engine stalling and rough idling may indicate an idle control issue."
    },
    {
        "id": "R13",
        "conditions": ["abs_warning_light", "brake_pedal_pulsation"],
        "conclusion": "abs_system_problem",
        "explanation": "An ABS warning and unusual brake pedal behavior may indicate an ABS issue."
    },
    {
        "id": "R14",
        "conditions": ["oil_pressure_warning", "engine_running"],
        "conclusion": "low_oil_pressure",
        "explanation": "An oil pressure warning while the engine is running requires immediate attention."
    },
    {
        "id": "R15",
        "conditions": ["engine_hard_to_start", "cold_weather"],
        "conclusion": "cold_start_problem",
        "explanation": "Difficulty starting in cold weather may indicate a cold-start issue."
    },
    {
        "id": "R16",
        "conditions": ["ac_not_cooling", "blower_fan_running"],
        "conclusion": "air_conditioning_problem",
        "explanation": "An operating blower with insufficient cooling may indicate an AC system issue."
    },
    {
        "id": "R17",
        "conditions": ["battery_warning_light", "lights_are_dim"],
        "conclusion": "charging_system_problem",
        "explanation": "A battery warning and dim lights may indicate a charging system issue."
    },
    {
        "id": "R18",
        "conditions": ["coolant_leak", "engine_overheating"],
        "conclusion": "coolant_leak_problem",
        "explanation": "Coolant leakage and overheating may indicate a cooling system fault."
    },
    {
        "id": "R19",
        "conditions": ["tire_vibration", "vibration_at_high_speed"],
        "conclusion": "wheel_balance_problem",
        "explanation": "Vibration at high speed may indicate a wheel balance problem."
    },
    {
        "id": "R20",
        "conditions": ["brake_squealing", "brake_noise"],
        "conclusion": "brake_pad_inspection_needed",
        "explanation": "Brake noise and squealing indicate that the braking system needs inspection."
    }
]
