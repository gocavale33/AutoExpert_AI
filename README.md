# AutoExpert AI
## Car Troubleshooting Expert System

### 1. Project Overview

AutoExpert AI is a rule-based expert system developed to identify possible vehicle problems based on user-provided symptoms.

The system collects vehicle symptoms, checks information consistency, applies diagnostic rules, and generates explanations for possible problems.

### 2. Project Objectives

- Identify possible vehicle problems.
- Apply artificial intelligence concepts using a rule-based approach.
- Use forward chaining for inference.
- Detect contradictory information.
- Explain the reasoning behind generated results.

### 3. System Architecture

The system consists of four main components:

**Knowledge Base**
- Contains 20 diagnostic rules.
- Stores symptom conditions and diagnostic conclusions.

**Inference Engine**
- Uses the Forward Chaining method.
- Matches user symptoms with diagnostic rules.
- Generates possible conclusions.

**Consistency Engine**
- Detects contradictory information.
- Prevents diagnosis when conflicting facts are detected.

**Explanation Facility**
- Displays activated rule IDs.
- Shows rule conditions and conclusions.
- Provides explanations and a diagnosis summary.

### 4. Diagnostic Coverage

The knowledge base covers possible problems related to:

- Battery and starting system
- Fuel system
- Engine performance
- Cooling system
- Brake system
- Tire pressure and vibration
- Steering system
- Air conditioning system

### 5. Technologies Used

- Python 3
- Pytest
- Rule-Based Expert System
- Forward Chaining Inference

### 6. Installation

Clone or download the project.

Navigate to the project directory:

```bash
cd AutoExpert_AI
```

Create a virtual environment:

```bash
python3 -m venv .venv
```

Activate the environment:

```bash
source .venv/bin/activate
```

Install testing dependency:

```bash
pip install pytest
```

### 7. How to Run

Start the application:

```bash
python main.py
```

Answer the vehicle symptom questions using Y or N.

### 8. Testing

Run the automated test suite:

```bash
python -m pytest -v
```

Latest verified test result:

**15 passed, 0 failed**

Test coverage includes:

- Consistency checking
- Individual diagnostic rules
- Forward chaining
- Multiple diagnoses
- Explanation facility
- Complete system integration

### 9. Project Structure

```text
AutoExpert_AI/
│
├── main.py
├── knowledge_base/
│   └── rules.py
├── engine/
│   ├── inference_engine.py
│   ├── consistency.py
│   └── explanation.py
├── tests/
│   ├── test_consistency.py
│   ├── test_inference_engine.py
│   └── test_system.py
└── README.md
```

### 10. Disclaimer

AutoExpert AI provides preliminary diagnostic suggestions based on predefined rules.

It does not provide confirmed vehicle diagnoses and cannot replace professional vehicle inspection.

For safety-critical vehicle problems, consult a qualified automotive technician.

### 11. Project Status

Core expert system functionality implemented.

- 20 diagnostic rules
- Forward chaining inference
- Consistency checking
- Explanation facility
- 15 successful automated tests

