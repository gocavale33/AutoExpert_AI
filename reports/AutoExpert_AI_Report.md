# AUTOEXPERT AI
## CMPE466 – EXPERT SYSTEMS
### Rule-Based Vehicle Troubleshooting Expert System

**Student Name:** Ahmet Arda Doğan  
**Student ID:** 2515030010  
**Lecturer:** Asst. Prof. Dr. A. Ahmed Hussain  
**Submission Date:** 23 December 2026

---

# Table of Contents

1. Introduction
2. Problem Statement
3. Objectives of the System
4. Literature Review
5. Knowledge Representation Model
6. System Architecture
7. Knowledge Base Design
8. Reasoning Mechanism
9. Implementation Details
10. Sample Queries & Inference Results
11. Evaluation
12. Limitations
13. Conclusion
14. References
15. Appendix – Screenshots & Test Evidence

---

## 1. Introduction

Artificial intelligence includes techniques that allow computer systems to represent knowledge and perform reasoning in a defined problem domain. An expert system is a knowledge-based application that uses domain-specific facts and rules to produce conclusions or recommendations.

AutoExpert AI is a rule-based expert system designed for preliminary vehicle troubleshooting. It collects symptoms from a user, compares the supplied facts with a predefined knowledge base, and produces possible diagnostic conclusions. The project is implemented in Python and demonstrates a knowledge base, a forward-chaining inference engine, an explanation facility, and consistency checking.

The system is intended for educational demonstration and preliminary troubleshooting. It does not replace a qualified automotive technician or a professional vehicle inspection.

## 2. Problem Statement

Vehicle symptoms can be difficult for non-specialists to interpret. Similar symptoms may be associated with different mechanical or electrical causes. A user may therefore need help organizing observed symptoms and understanding what those symptoms could indicate.

The problem addressed by AutoExpert AI is how to represent a limited set of automotive troubleshooting knowledge as explicit rules and apply those rules consistently to user-provided facts. The system also needs to identify contradictory facts so that it does not treat incompatible information as a reliable basis for a conclusion.

The project focuses on a selected set of engine-starting, battery, and starter-related symptoms. Its conclusions are limited to the rules included in its knowledge base.

## 3. Objectives of the System

The main objectives are:

- To develop a Python-based rule-based expert system for preliminary vehicle troubleshooting.
- To represent automotive troubleshooting knowledge using at least 20 IF–THEN production rules.
- To implement a forward-chaining inference mechanism.
- To collect symptoms interactively from the user.
- To provide explanations showing which rule and conditions support an inferred conclusion.
- To detect contradictory input facts through consistency checking.
- To test the main system components using automated tests.
- To demonstrate successful inference and multiple rule activation through sample queries.

## 4. Literature Review

Expert systems use encoded domain knowledge and reasoning procedures to solve problems within a defined area. Hayes-Roth (1984) describes the general concepts and architecture of knowledge-based expert systems, providing a foundation for separating represented knowledge from the mechanism that reasons with it.

Valavanis, Kokkinaki, and Tzafestas (1994) survey knowledge-based expert systems in engineering applications. Their work is relevant because it discusses expert-system fundamentals and knowledge-representation techniques in engineering domains.

Dankel (1987) compares knowledge-representation approaches including logic, production rules, semantic networks, and frames, including their application to mechanical systems. This supports the use of production rules as an explicit way to encode troubleshooting knowledge.

Prentzas and Hatzilygeroudis (2007) discuss rule-based and case-based reasoning, describing their strengths, limitations, and possible integration. Their discussion provides context for choosing a rule-based approach when the project knowledge can be expressed as explicit condition–conclusion relationships.

Wagner (2017) analyzes 311 expert-system case studies published between 1984 and 2016. The study examines trends in expert-system development and reports that rule-based knowledge representations remain important in expert-system applications.

These studies provide a theoretical basis for the architecture and representation approach used in AutoExpert AI. They do not, however, validate the correctness of every automotive rule in this particular implementation. The project's rules and conclusions should therefore be understood as a limited educational knowledge base.

## 5. Knowledge Representation Model

AutoExpert AI represents troubleshooting knowledge using production rules in the form:

```text
IF <one or more conditions are true>
THEN <diagnostic conclusion>
```

The facts represent symptoms or observations supplied by the user. A rule contains conditions that must match the current fact set and a conclusion that can be added when those conditions are satisfied.

A simplified example is:

```text
IF engine_does_not_start
AND lights_are_dim
THEN battery_problem
```

The identifiers used in the program are machine-readable representations of symptom facts and diagnostic conclusions. Rule identifiers, such as `R01` and `R02`, make it possible to refer to individual rules in the inference trace and explanation output.

## 6. System Architecture

The system is organized into separate components:

1. **User interaction (`main.py`):** collects symptom answers and coordinates the diagnostic process.
2. **Knowledge base (`knowledge_base/rules.py`):** stores the predefined troubleshooting rules.
3. **Inference engine (`engine/inference_engine.py`):** applies forward chaining to the current facts and records fired rules.
4. **Consistency checker (`engine/consistency.py`):** checks for incompatible facts before relying on the input.
5. **Explanation facility (`engine/explanation.py`):** presents the rule and reasoning behind a conclusion.
6. **Automated tests (`tests/`):** test inference, consistency, and system behavior.

### 6.1 Architecture Overview

```text
User
 |
 v
main.py – Interactive symptom collection
 |
 v
Consistency Checker
 |
 +---- conflict found ----> Report contradiction / stop diagnosis
 |
 v
Knowledge Base (20 IF–THEN rules)
 |
 v
Forward-Chaining Inference Engine
 |
 v
Inferred Conclusions + Fired Rule Trace
 |
 v
Explanation Facility
 |
 v
Diagnostic Summary
```

This diagram represents the implemented forward-chaining workflow. A separate backward-chaining mechanism is not included in the current implementation.

## 7. Knowledge Base Design

The knowledge base is stored in `knowledge_base/rules.py`. It contains 20 predefined IF–THEN rules for a selected set of vehicle troubleshooting symptoms and possible causes.

Each rule has a unique identifier, a set of required conditions, and a conclusion. The inference engine compares the conditions with the facts collected from the user. When the conditions match, the rule can fire and contribute its conclusion to the fact set.

Two rules demonstrated during testing are:

| Rule | Demonstrated conclusion |
|---|---|
| R01 | `battery_problem` |
| R02 | `starter_problem` |

The knowledge base is deliberately limited in scope. It is not a complete automotive diagnostic database and does not cover every make, model, component, or failure mode.

## 8. Reasoning Mechanism

The implemented reasoning method is forward chaining, a data-driven approach. It begins with facts supplied by the user and checks which rule conditions match those facts. When a rule fires, its conclusion is added to the known facts. The engine can then continue evaluating rules using the expanded fact set.

The process can be summarized as follows:

1. Collect symptom facts.
2. Check the facts for known contradictions.
3. If a conflict is found, report it and stop the diagnostic process.
4. Otherwise, compare the facts with the conditions of the knowledge-base rules.
5. Fire matching rules and add their conclusions.
6. Record the fired rule identifiers.
7. Present the conclusions and their explanations.

The current version implements forward chaining. Backward chaining is not implemented and is recorded as a limitation relative to the broader project-option requirement.

## 9. Implementation Details

The application is implemented in Python and organized into modules.

| File or directory | Responsibility |
|---|---|
| `main.py` | Interactive symptom collection and application flow |
| `knowledge_base/rules.py` | Predefined diagnostic rules |
| `engine/inference_engine.py` | Forward-chaining inference |
| `engine/consistency.py` | Contradiction detection |
| `engine/explanation.py` | Explanation of inferred results |
| `tests/test_inference_engine.py` | Inference-engine tests |
| `tests/test_consistency.py` | Consistency-checking tests |
| `tests/test_system.py` | System-level tests |
| `README.md` | Project overview and usage information |

The interactive program asks the user to provide symptom answers. The resulting facts are checked for consistency and then passed to the inference engine. The explanation facility presents the activated rule and the conclusion reached by the system.

The project uses Python's `pytest` framework for automated testing.

## 10. Sample Queries & Inference Results

This section presents three practical demonstrations. The results below are based on terminal outputs reported during project testing.

### 10.1 Successful Inference – R01

The first demonstration uses the symptoms that the engine does not start and the lights are dim.

**Observed result:** Rule `R01` was activated and the system inferred `battery_problem`. The interactive test also displayed an explanation and a diagnostic summary.

### 10.2 Multiple Rule Activation

**Input facts:**

```python
[
    "engine_does_not_start",
    "lights_are_dim",
    "clicking_sound",
    "engine_does_not_crank"
]
```

**Actual terminal result:**

```text
===== SCENARIO 1: MULTIPLE RULE ACTIVATION =====
Initial Facts: ['engine_does_not_start', 'lights_are_dim', 'clicking_sound', 'engine_does_not_crank']
Activated Rules: ['R01', 'R02']
Conclusions: ['battery_problem', 'starter_problem']
```

The output demonstrates that two rules were activated during one inference run and that two conclusions were produced.

### 10.3 Consistency Checking

**Input facts:**

```python
[
    "engine_running",
    "engine_does_not_start"
]
```

**Actual terminal result:**

```text
===== SCENARIO 2: CONSISTENCY CHECKING =====
Input Facts: ['engine_running', 'engine_does_not_start']
Is Consistent: False
Detected Conflicts:
{'facts': ['engine_running', 'engine_does_not_start'],
 'explanation': 'The engine cannot be reported as running and unable to start at the same time.'}
```

The consistency checker returned `False` and supplied an explanation of the contradiction.

## 11. Evaluation

The project was evaluated using interactive demonstrations and automated tests.

### 11.1 Functional Demonstrations

| Test scenario | Expected behavior | Observed result |
|---|---|---|
| Successful inference | R01 produces `battery_problem` | Observed in the interactive run |
| Multiple rule activation | R01 and R02 fire | Both rules fired; two conclusions produced |
| Consistency checking | Contradictory facts are detected | `is_consistent` returned `False` and an explanation was produced |

### 11.2 Automated Testing

The student reported the following terminal summary after running `python -m pytest -v`:

| Metric | Result |
|---|---:|
| Total tests | 15 |
| Passed | 15 |
| Failed | 0 |

All 15 reported automated tests passed. This result supports the tested behavior of the implemented components, but it does not establish that the system can correctly diagnose every real-world vehicle fault.

## 12. Limitations

AutoExpert AI has several limitations:

1. **Limited knowledge base:** The system contains 20 predefined rules and cannot reason about faults that are not represented in those rules.
2. **Dependence on user input:** Incorrect or incomplete symptom answers can affect the conclusions.
3. **No live vehicle connection:** The current version does not obtain data directly from vehicle sensors or an OBD-II interface.
4. **Limited diagnostic coverage:** The rules address selected engine-starting, battery, and starter-related situations rather than all vehicle systems.
5. **No automatic learning:** The system does not learn new rules from previous cases.
6. **Forward chaining only:** The current implementation does not include backward chaining.
7. **Preliminary conclusions:** Similar symptoms can have different causes. Results are troubleshooting suggestions, not confirmed mechanical diagnoses.

## 13. Conclusion

AutoExpert AI demonstrates the development of a rule-based expert system for preliminary vehicle troubleshooting. It represents domain knowledge through 20 predefined IF–THEN rules and uses a forward-chaining inference engine to derive conclusions from user-provided symptoms.

The implementation also includes interactive symptom collection, an explanation facility, and consistency checking. Demonstrations showed successful activation of R01, simultaneous activation of R01 and R02, and detection of contradictory facts. The student-reported automated test run completed with 15 tests passed.

The project provided practical experience in knowledge representation, production rules, inference mechanisms, Python modular design, and automated testing. Further development could extend the knowledge base, add backward chaining, and validate the diagnostic rules with qualified automotive expertise.

## 14. References

Dankel, D. D. (1987). *Knowledge representation for expert systems: A survey and evaluation of techniques* (SAE Technical Paper No. 870110). SAE International. https://doi.org/10.4271/870110

Hayes-Roth, F. (1984). The knowledge-based expert system: A tutorial. *Computer, 17*(9), 11–28. https://doi.org/10.1109/MC.1984.1659242

Prentzas, J., & Hatzilygeroudis, I. (2007). Categorizing approaches combining rule-based and case-based reasoning. *Expert Systems, 24*(2), 97–122. https://doi.org/10.1111/j.1468-0394.2007.00423.x

Valavanis, K. P., Kokkinaki, A. I., & Tzafestas, S. G. (1994). Knowledge-based (expert) systems in engineering applications: A survey. *Journal of Intelligent & Robotic Systems, 10*(2), 113–145. https://doi.org/10.1007/BF01258225

Wagner, W. P. (2017). Trends in expert system development: A longitudinal content analysis of over thirty years of expert system case studies. *Expert Systems with Applications, 76*, 85–96. https://doi.org/10.1016/j.eswa.2017.01.028

## 15. Appendix – Screenshots & Test Evidence

The following screenshots should be inserted into the final submission. Use screenshots captured from the student's own terminal and development environment.

### Appendix A – Successful Inference

**Insert screenshot:** Interactive symptom collection showing the R01 activation, `battery_problem` conclusion, and explanation output.

### Appendix B – Multiple Rule Activation

**Insert screenshot:** Terminal output showing `Activated Rules: ['R01', 'R02']` and both conclusions.

### Appendix C – Consistency Checking

**Insert screenshot:** Terminal output showing `Is Consistent: False` and the conflict explanation.

### Appendix D – Automated Testing

**Insert screenshot:** Full terminal output from `python -m pytest -v`, showing 15 tests passed.

### Appendix E – Project Structure

**Insert screenshot:** Terminal or VS Code Explorer showing the `engine`, `knowledge_base`, and `tests` directories and the main project files.

### Appendix F – Repository

**Insert screenshot or repository reference:** The public GitHub repository page for `gocavale33/AutoExpert_AI`.

---

**Academic integrity and verification note:** This report draft was organized with AI assistance using project details and terminal results supplied during the work. The student should review the final document, insert original screenshots, verify the implementation against the source code, and ensure that all course-specific submission requirements are met.
