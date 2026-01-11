# scenario_forge → ABC Verification → Hades/Echo/Nemesis Workflow

**Complete workflow for processing scenario_forge artificial data through ABC verification to Hades/Echo/Nemesis analysis pipeline.**

[![Python 3.11](https://img.shields.io/badge/Python-3.11-blue?style=flat-square)](https://www.python.org/downloads/)
[![ABC Integration](https://img.shields.io/badge/ABC-Integrated-green?style=flat-square)](https://github.com/aidanduffy68-prog/ABC)

Copyright (c) 2026 GH Systems. All rights reserved.

---

## Overview

This package provides a **standalone workflow orchestrator** that integrates scenario_forge artificial data generation with ABC cryptographic verification and the Hades/Echo/Nemesis processing pipeline.

### Workflow Flow

```
scenario_forge → ABC Verification → Hades/Echo/Nemesis Processing
     ↓                ↓                        ↓
 Generate          Verify                   Process
 artificial       labeling,                behavioral
 AML scenario     intent,                  profiling,
                 provenance               coordination
                                        detection,
                                        targeting
```

**ABC verifies inputs, not outputs.** This workflow ensures all scenario_forge artificial data is ABC-verified before entering the Hades/Echo/Nemesis processing pipeline, providing complete audit trails and regulatory compliance.

---

## Installation

### Prerequisites

This package requires:
- **Python 3.11+**
- **ABC** (parent repository) - for cryptographic verification and Hades/Echo/Nemesis pipeline
- **scenario_forge** - for artificial AML scenario generation

### Install from Source

```bash
# Clone this repository
git clone https://github.com/aidanduffy68-prog/output.git
cd output

# Install the package
pip install -e .
```

### Dependencies

See `pyproject.toml` for full dependency list. Key dependencies:
- `scenario-forge` - Artificial AML scenario generation
- ABC components (see [Dependencies on ABC](#dependencies-on-abc) below)

---

## Quick Start

### Basic Usage

```python
from scenario_forge_abc_workflow import ScenarioForgeWorkflow
from scenario_forge import cross_chain_laundering

# Generate scenario
scenario = cross_chain_laundering()
scenario_dict = convert_scenario_to_dict(scenario)

# Process through workflow
workflow = ScenarioForgeWorkflow()
verified, compiled_intelligence, verification_details = workflow.process_scenario(
    scenario_data=scenario_dict,
    declared_intent="model_evaluation",
    generate_receipt=True
)

if verified:
    print(f"✅ Verified and processed: {compiled_intelligence.compilation_id}")
    print(f"   Receipt ID: {verification_details['receipt_id']}")
else:
    print(f"❌ Verification failed: {verification_details['errors']}")
```

### Run Demo

```bash
python examples/demo_workflow.py
```

---

## Dependencies on ABC

This workflow package **depends on ABC components** from the parent ABC repository. Specifically:

### Required ABC Components

1. **ABC Receipt Generation** (`src.shared.receipts.CryptographicReceiptGenerator`)
   - Generates cryptographic receipts for verified data
   - Provides hash verification and integrity checks

2. **ABC Compilation Engine** (`src.verticals.ai_verification.core.nemesis.compilation_engine.ABCCompilationEngine`)
   - Hades/Echo/Nemesis processing pipeline
   - Behavioral profiling, coordination detection, targeting packages

### Integration Approach

This package is designed to work **alongside** the ABC repository. To use this workflow:

1. Clone both repositories:
   ```bash
   # ABC repository
   git clone <ABC_REPO_URL> abc
   
   # This workflow repository
   git clone https://github.com/aidanduffy68-prog/output.git workflow
   ```

2. Install ABC dependencies (see ABC README)

3. Install this workflow package:
   ```bash
   cd workflow
   pip install -e .
   ```

4. Use the workflow (ABC imports will work if ABC is in your Python path)

### Standalone Considerations

This package is a **workflow orchestrator**, not a replacement for ABC. It:
- ✅ Orchestrates the workflow (scenario_forge → ABC → Hades/Echo/Nemesis)
- ✅ Provides verification logic specific to scenario_forge
- ✅ Simplifies the integration process
- ❌ Does not include ABC core components (use ABC repository for those)
- ❌ Does not include scenario_forge (separate dependency)

---

## Architecture

### Components

1. **ScenarioForgeVerifier** (`scenario_forge_abc_workflow.verification`)
   - Verifies scenario_forge artificial data
   - Checks labeling, intent, provenance
   - Generates ABC receipts

2. **ScenarioForgeWorkflow** (`scenario_forge_abc_workflow.workflow`)
   - Orchestrates complete workflow
   - Coordinates verification and processing
   - Returns compiled intelligence with receipt

3. **ABC Integration** (from ABC repository)
   - Cryptographic receipt generation
   - Hades/Echo/Nemesis pipeline
   - Compilation engine

### Workflow Steps

1. **Generate** - scenario_forge creates artificial AML scenario
2. **Verify** - ABC verifies labeling, intent, provenance
3. **Process** - Hades/Echo/Nemesis analyzes verified data
4. **Receipt** - Cryptographic proof of complete workflow

---

## ABC Verification Checks

ABC verifies the following before allowing data into Hades/Echo/Nemesis:

### 1. Artificial Data Labeling ✅
- Checks for explicit "ARTIFICIAL_DATA" markers
- Verifies data is properly labeled as artificial
- Ensures compliance with governance requirements

### 2. Intent Verification ✅
- Validates scenario intent (SANCTIONS_EVASION, LAUNDERING, etc.)
- Checks intent matches declared use case
- Ensures data is used as intended

### 3. Provenance Validation ✅
- Verifies provenance metadata exists
- Checks scenario_id, timestamps, source information
- Ensures complete traceability

### 4. Hash Integrity ✅
- Validates scenario hash exists
- Ensures data integrity
- Detects tampering or corruption

---

## Benefits

### 1. Compliance & Auditability
- **Complete audit trail**: scenario_forge → ABC → Hades/Echo/Nemesis
- **Cryptographic proof**: Every processed scenario has a receipt
- **Regulatory compliance**: Proof that artificial data was properly labeled

### 2. Data Integrity
- **ABC prevents ungoverned data** from entering the pipeline
- **Hash verification** ensures data hasn't been tampered
- **Intent verification** ensures data is used as declared

### 3. Trust & Safety
- **Hades/Echo/Nemesis only processes ABC-verified data**
- **Analysts can trust outputs** knowing inputs were verified
- **Complete traceability** from generation to analysis

### 4. Separation of Concerns
- **ABC = Verification layer** (checks data integrity)
- **Hades/Echo/Nemesis = Processing layer** (analyzes data)
- **This package = Workflow orchestrator** (coordinates the flow)

---

## Examples

See `examples/` directory for complete examples:

- `demo_workflow.py` - Complete workflow demonstration
- `batch_processing.py` - Process multiple scenarios
- `verification_only.py` - Verification without processing

---

## Documentation

- [Workflow Documentation](docs/WORKFLOW.md) - Detailed workflow documentation
- [ABC Repository](https://github.com/aidanduffy68-prog/ABC) - ABC core components
- [scenario_forge Documentation](../../scenario_forge/README.md) - scenario_forge library

---

## License

Proprietary - GH Systems

---

**GH Systems** - Compiling behavioral bytecode so lawful actors win the economic battlefield.

