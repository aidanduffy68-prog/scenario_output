#!/usr/bin/env python3
"""
Demo: scenario_forge → ABC Verification → Hades/Echo/Nemesis Workflow

Demonstrates the complete workflow:
1. Generate scenario with scenario_forge
2. Verify with ABC (checks labeling, intent, provenance)
3. Process through Hades/Echo/Nemesis pipeline
4. Return compiled intelligence with cryptographic receipt

Copyright (c) 2026 GH Systems. All rights reserved.
"""

import sys
import json
from pathlib import Path

# Add project root to path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

try:
    from scenario_forge import cross_chain_laundering, generate_narrative
    SCENARIO_FORGE_AVAILABLE = True
except ImportError:
    SCENARIO_FORGE_AVAILABLE = False
    print("⚠️  scenario_forge not available. Install scenario_forge separately.")

from scenario_forge_abc_workflow import ScenarioForgeWorkflow


def scenario_to_dict(scenario):
    """Convert scenario_forge Scenario object to dict"""
    scenario_dict = {
        "scenario_id": scenario.scenario_id,
        "intent": scenario.intent.value if hasattr(scenario.intent, 'value') else str(scenario.intent),
        "created_at": scenario.created_at.isoformat() if hasattr(scenario.created_at, 'isoformat') else str(scenario.created_at),
        "metadata": {
            "artificial_data": True,
            "source": "scenario_forge",
            "ARTIFICIAL_DATA_DO_NOT_USE_FOR_REAL_CASES": True
        },
        "provenance": {
            "source": "scenario_forge",
            "created_at": scenario.created_at.isoformat() if hasattr(scenario.created_at, 'isoformat') else str(scenario.created_at),
            "intent": scenario.intent.value if hasattr(scenario.intent, 'value') else str(scenario.intent)
        },
        "transaction_graph": scenario.transaction_graph,
        "entity_roles": scenario.entity_roles if hasattr(scenario, 'entity_roles') else {},
        "motifs_used": scenario.motifs_used if hasattr(scenario, 'motifs_used') else [],
        "jurisdiction_assumptions": [
            j.code if hasattr(j, 'code') else str(j) 
            for j in (scenario.jurisdiction_assumptions if hasattr(scenario, 'jurisdiction_assumptions') else [])
        ]
    }
    
    # Try to get narrative
    try:
        if SCENARIO_FORGE_AVAILABLE:
            narrative = generate_narrative(scenario)
            scenario_dict["narrative"] = narrative
    except:
        pass
    
    # Try to get hash
    if hasattr(scenario, 'scenario_hash'):
        scenario_dict["scenario_hash"] = scenario.scenario_hash
    
    return scenario_dict


def main():
    """Run the complete workflow demo"""
    print("=" * 80)
    print("Demo: scenario_forge → ABC Verification → Hades/Echo/Nemesis Workflow")
    print("=" * 80)
    print()
    
    if not SCENARIO_FORGE_AVAILABLE:
        print("❌ scenario_forge not available. Cannot run demo.")
        print("   Install scenario_forge: cd scenario_forge && pip install -e .")
        return 1
    
    # Step 1: Generate scenario with scenario_forge
    print("Step 1: Generating scenario with scenario_forge...")
    print("-" * 80)
    try:
        scenario = cross_chain_laundering()
        scenario_dict = scenario_to_dict(scenario)
        print(f"✅ Generated scenario: {scenario_dict['scenario_id']}")
        print(f"   Intent: {scenario_dict['intent']}")
        print(f"   Transactions: {scenario_dict['transaction_graph'].number_of_edges() if hasattr(scenario_dict['transaction_graph'], 'number_of_edges') else 'N/A'}")
        print()
    except Exception as e:
        print(f"❌ Error generating scenario: {e}")
        return 1
    
    # Step 2: Verify with ABC
    print("Step 2: Verifying scenario with ABC...")
    print("-" * 80)
    try:
        workflow = ScenarioForgeWorkflow()
    except ImportError as e:
        print(f"❌ ABC components not available: {e}")
        print("   Please ensure ABC repository is installed and in Python path.")
        print("   See README.md for installation instructions.")
        return 1
    
    verified, compiled, verification_details = workflow.process_scenario(
        scenario_data=scenario_dict,
        declared_intent="model_evaluation",
        generate_receipt=True
    )
    
    if not verified:
        print("❌ ABC Verification Failed")
        print(f"   Errors: {verification_details.get('errors', [])}")
        print(f"   Warnings: {verification_details.get('warnings', [])}")
        print()
        print("Verification Details:")
        print(json.dumps(verification_details, indent=2, default=str))
        return 1
    
    print("✅ ABC Verification Passed")
    print(f"   Receipt ID: {verification_details.get('receipt_id', 'N/A')}")
    print(f"   Intelligence Hash: {verification_details.get('intelligence_hash', 'N/A')}")
    print()
    
    # Step 3: Show compiled intelligence
    if compiled:
        print("Step 3: Hades/Echo/Nemesis Processing Complete")
        print("-" * 80)
        print(f"✅ Compilation ID: {compiled.compilation_id}")
        print(f"   Actor: {compiled.actor_name} ({compiled.actor_id})")
        print(f"   Compilation Time: {compiled.compilation_time_ms:.2f}ms")
        print(f"   Confidence Score: {compiled.confidence_score:.2%}")
        
        if compiled.behavioral_signature:
            print(f"   Behavioral Signature: {compiled.behavioral_signature.actor_id}")
        
        if compiled.relationships:
            print(f"   Relationships Detected: {len(compiled.relationships)}")
        
        if compiled.threat_forecast:
            print(f"   Threat Forecast: {compiled.threat_forecast.risk_level if hasattr(compiled.threat_forecast, 'risk_level') else 'N/A'}")
        
        print()
        
        print("Workflow Summary:")
        print("-" * 80)
        print("✅ scenario_forge → Generated artificial AML scenario")
        print("✅ ABC Verification → Verified labeling, intent, provenance")
        print("✅ Hades/Echo/Nemesis → Processed verified data through pipeline")
        print("✅ Cryptographic Receipt → Generated for audit trail")
        print()
        
        print("🎉 Complete workflow successful!")
        print()
        print("This demonstrates:")
        print("  • scenario_forge generates properly labeled artificial data")
        print("  • ABC verifies data integrity before processing")
        print("  • Hades/Echo/Nemesis processes only ABC-verified data")
        print("  • Complete audit trail with cryptographic proof")
        print()
    else:
        print("❌ Hades/Echo/Nemesis processing failed")
        return 1
    
    return 0


if __name__ == "__main__":
    sys.exit(main())

