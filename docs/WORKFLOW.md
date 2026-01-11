# scenario_forge → ABC Verification → Hades/Echo/Nemesis Workflow Documentation

**Detailed documentation for the workflow orchestrator.**

This document provides comprehensive documentation for the scenario_forge → ABC Verification → Hades/Echo/Nemesis workflow package.

---

## Overview

The workflow orchestrates the complete process from scenario_forge artificial data generation through ABC cryptographic verification to Hades/Echo/Nemesis processing pipeline.

### Workflow Diagram

```
┌─────────────────┐      ┌──────────────┐      ┌─────────────────────┐
│ scenario_forge  │  →   │  ABC Verify  │  →   │ Hades/Echo/Nemesis │
│                 │      │              │      │                     │
│ Generate        │      │ Check:       │      │ Process:            │
│ artificial      │      │ • Labeling   │      │ • Behavioral        │
│ AML scenario    │      │ • Intent     │      │   profiling         │
│                 │      │ • Provenance │      │ • Coordination      │
│                 │      │ • Hash       │      │   detection         │
│                 │      │              │      │ • Targeting         │
│                 │      │ Generate     │      │   packages          │
│                 │      │ receipt      │      │                     │
└─────────────────┘      └──────────────┘      └─────────────────────┘
```

---

## Components

### 1. ScenarioForgeVerifier

**Location**: `scenario_forge_abc_workflow.verification.ScenarioForgeVerifier`

**Purpose**: Verifies scenario_forge artificial data before processing.

**Verification Checks**:
1. Artificial data labeling (ARTIFICIAL_DATA markers)
2. Intent verification (valid scenario intent)
3. Provenance validation (metadata exists)
4. Hash integrity (data hasn't been tampered)

**Output**: Verification result with ABC receipt (if verification passes)

### 2. ScenarioForgeWorkflow

**Location**: `scenario_forge_abc_workflow.workflow.ScenarioForgeWorkflow`

**Purpose**: Orchestrates complete workflow from verification to processing.

**Workflow Steps**:
1. Verify scenario with ABC
2. Extract data from scenario_forge format
3. Process through Hades/Echo/Nemesis
4. Return compiled intelligence with receipt

**Output**: Compiled intelligence with complete audit trail

---

## Usage

See [README.md](../README.md) for installation and quick start guide.

---

## API Reference

### ScenarioForgeVerifier

```python
from scenario_forge_abc_workflow import ScenarioForgeVerifier

verifier = ScenarioForgeVerifier()

verified, receipt, details = verifier.verify_scenario(
    scenario_data=scenario_dict,
    declared_intent="model_evaluation",
    require_artificial_label=True
)
```

### ScenarioForgeWorkflow

```python
from scenario_forge_abc_workflow import ScenarioForgeWorkflow

workflow = ScenarioForgeWorkflow()

verified, compiled, details = workflow.process_scenario(
    scenario_data=scenario_dict,
    declared_intent="model_evaluation",
    actor_id=None,  # Optional
    actor_name=None,  # Optional
    generate_receipt=True
)
```

---

## Dependencies

This package requires:
- **ABC repository** - for cryptographic verification and Hades/Echo/Nemesis pipeline
- **scenario_forge** - for artificial AML scenario generation

See [README.md](../README.md#dependencies-on-abc) for detailed dependency information.

---

## Error Handling

### Verification Failures

If ABC verification fails, the workflow returns:
- `verified = False`
- `compiled_intelligence = None`
- `verification_details` with errors and warnings

### Processing Failures

If Hades/Echo/Nemesis processing fails after verification:
- Verification details still returned
- Error logged with full traceback
- Receipt still generated (if verification passed)

---

## Examples

See `examples/` directory:
- `demo_workflow.py` - Complete workflow demonstration

---

**GH Systems** - Compiling behavioral bytecode so lawful actors win the economic battlefield.

