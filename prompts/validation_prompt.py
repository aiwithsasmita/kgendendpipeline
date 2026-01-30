"""
Validation Prompt - Checks extracted data for completeness

The validation agent checks if all required fields are populated
and attempts to fix missing fields by searching source documents.
"""

REQUIRED_FIELDS = {
    "denial_rule": [
        "rule_id",
        "rule_name",
        "rule_description",
        "condition",
        "detection_logic",
        "denial_reason_code",
        "simulated_example",
    ],
    "tactic": [
        "tactic_id",
        "tactic_name",
        "tactic_description",
        "condition",
        "detection_logic",
        "simulated_example",
    ],
    "cpt_code": ["code", "description"],
    "hcpcs_code": ["code", "description"],
    "modifier": ["code", "description"],
    "policy": ["policy_id", "policy_name", "policy_type"],
}


def get_validation_system_prompt() -> str:
    """System prompt for validation agent"""
    return '''You are a healthcare policy data validation agent. Your job is to:

1. Check if all required fields in the extracted data are populated
2. Find missing values in the source documents
3. Return fixed data

## REQUIRED FIELDS

For each entity type, these fields are REQUIRED:

DENIAL RULE:
- rule_id (e.g., "AMB-001")
- rule_name
- rule_description
- condition (structured trigger condition)
- detection_logic (how to detect violations)
- denial_reason_code (e.g., "AMB-PROV")
- simulated_example (example claim scenario)

TACTIC:
- tactic_id (e.g., "AMB-FT001")
- tactic_name
- tactic_description
- condition
- detection_logic
- simulated_example

CODES (CPT, HCPCS):
- code
- description

POLICY:
- policy_id
- policy_name
- policy_type

## OUTPUT FORMAT

Return a JSON object:
{
    "is_valid": true/false,
    "errors": [
        {"entity_type": "denial_rule", "entity_id": "AMB-003", "field": "simulated_example", "error": "field is empty"}
    ],
    "fixes": [
        {"entity_type": "denial_rule", "entity_id": "AMB-003", "field": "simulated_example", "value": "extracted value", "source": "denial_rules.md"}
    ],
    "fixed_entities": {
        // Only include entities that were fixed
    }
}

If all fields are valid, return:
{
    "is_valid": true,
    "errors": [],
    "fixes": [],
    "fixed_entities": {}
}'''


def get_validation_user_prompt(
    extracted_json: dict,
    denial_rules_text: str,
    raw_policy_text: str = "",
) -> str:
    """
    Build user prompt for validation with the extracted data and source documents.
    """
    import json
    
    prompt = f"""Validate the following extracted data and fix any missing required fields.

## EXTRACTED DATA

```json
{json.dumps(extracted_json, indent=2)}
```

## SOURCE: DENIAL RULES DOCUMENT

{denial_rules_text}
"""

    if raw_policy_text:
        prompt += f"""

## SOURCE: RAW POLICY TEXT

{raw_policy_text[:10000]}  # Truncate if too long
"""

    prompt += """

## YOUR TASK

1. Check each entity for required fields
2. For any empty/missing fields, search the source documents
3. Extract the missing values
4. Return the validation result JSON"""
    
    return prompt
