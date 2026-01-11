"""
scenario_forge → ABC Verification → Hades/Echo/Nemesis Workflow

Standalone workflow orchestrator for processing scenario_forge artificial data
through ABC verification to Hades/Echo/Nemesis analysis pipeline.

Copyright (c) 2026 GH Systems. All rights reserved.
"""

from .verification import ScenarioForgeVerifier
from .workflow import ScenarioForgeWorkflow

__version__ = "0.1.0"
__all__ = ["ScenarioForgeVerifier", "ScenarioForgeWorkflow"]

