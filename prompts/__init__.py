"""
Prompts for the extraction system
"""
from .extraction_prompt import get_extraction_system_prompt, get_extraction_user_prompt
from .validation_prompt import get_validation_system_prompt, get_validation_user_prompt
from .discovery_prompt import get_discovery_system_prompt, get_discovery_user_prompt

__all__ = [
    "get_extraction_system_prompt",
    "get_extraction_user_prompt",
    "get_validation_system_prompt",
    "get_validation_user_prompt",
    "get_discovery_system_prompt",
    "get_discovery_user_prompt",
]
