"""
Extraction System Prompt with Neo4j Ontology Schema

This prompt is designed for caching - the ontology schema (700+ lines) 
is included in the system prompt and cached for 1 hour to save costs.
"""

# The Neo4j ontology schema - this gets cached
ONTOLOGY_SCHEMA = '''
// NEO4J SCHEMA FOR HEALTHCARE DENIAL RULES & FRAUD DETECTION SYSTEM
// This schema models policies, denial rules, tactics, codes, and fraud patterns

// NODE TYPES:

1. POLICY NODE
   Properties:
   - policy_id: Unique identifier (REQUIRED)
   - policy_name: Name of the policy
   - policy_type: Type (e.g., "Medical", "Pharmacy", "Reimbursement")
   - version: Policy version number
   - effective_date: When policy becomes effective
   - issuer: Organization that issued the policy (e.g., "UnitedHealthcare")
   - extracted_text: Full extracted text
   - summary: Brief summary
   - source_url: Source URL

2. DENIAL RULE NODE
   Properties:
   - rule_id: Unique identifier (REQUIRED, e.g., "AMB-001", "DT-001")
   - rule_name: Name of the rule
   - rule_description: Detailed description
   - rule_type: Type (e.g., "Coding", "Authorization", "Medical Necessity")
   - condition: Condition that triggers the rule (structured text)
   - detection_logic: Logical expression for detection
   - denial_reason_code: Standard denial code (e.g., "AMB-PROV", "DT-PRES-DUP")
   - simulated_example: Example scenario demonstrating the rule
   - active: Boolean - if rule is active

3. TACTIC NODE (Fraud Pattern)
   Properties:
   - tactic_id: Unique identifier (REQUIRED, e.g., "AMB-FT001")
   - tactic_name: Name of the tactic
   - tactic_description: Detailed description
   - tactic_type: Type (e.g., "Fraud", "Abuse")
   - condition: Condition when tactic applies
   - detection_logic: Logic for detecting this tactic
   - simulated_example: Example fraud scenario
   - risk_level: Risk level (HIGH, MEDIUM, LOW)
   - exploited_codes: List of codes exploited
   - misused_modifiers: List of modifiers misused

4. CPT CODE NODE
   Properties:
   - code: CPT code (REQUIRED, e.g., "99213")
   - description: Full description

5. HCPCS CODE NODE
   Properties:
   - code: HCPCS code (REQUIRED, e.g., "A0427", "G0480")
   - description: Full description

6. MODIFIER NODE
   Properties:
   - code: Modifier code (REQUIRED, e.g., "25", "59", "RH")
   - description: Description
   - usage_notes: Notes on proper usage

7. ATTACHMENT NODE
   Properties:
   - attachment_id: Unique ID (REQUIRED, e.g., "ATT-{policy_id}-001")
   - policy_id: Parent policy ID
   - attachment_name: Meaningful name
   - attachment_description: What the attachment contains
   - file_path: Path to file
   - data_type: Type (code_list, modifier_list, bundled_codes, etc.)

// RELATIONSHIPS:

Policy Relationships:
- (Policy)-[:CONTAINS_RULE]->(DenialRule)
- (Policy)-[:CONTAINS_TACTIC]->(Tactic)
- (Policy)-[:HAS_ATTACHMENT]->(Attachment)

Denial Rule Relationships:
- (DenialRule)-[:APPLIES_TO_CPT]->(CPTCode)
- (DenialRule)-[:APPLIES_TO_HCPCS]->(HCPCSCode)
- (DenialRule)-[:REQUIRES_MODIFIER]->(Modifier)
- (DenialRule)-[:REFERENCES_ATTACHMENT]->(Attachment)
- (DenialRule)-[:TRIGGERS_TACTIC]->(Tactic)

Tactic Relationships:
- (Tactic)-[:APPLIES_TO_CPT]->(CPTCode)
- (Tactic)-[:APPLIES_TO_HCPCS]->(HCPCSCode)
- (Tactic)-[:REQUIRES_MODIFIER]->(Modifier)

Code Relationships:
- (CPTCode)-[:BUNDLED_WITH]->(CPTCode)
- (HCPCSCode)-[:BUNDLED_WITH]->(HCPCSCode)
'''


def get_extraction_system_prompt() -> str:
    """
    Get the system prompt for extraction with ontology schema.
    This prompt is designed to be cached by Anthropic's prompt caching.
    """
    return f'''You are a healthcare policy extraction agent specialized in extracting structured data from insurance policy documents.

## NEO4J ONTOLOGY SCHEMA (CACHED)

{ONTOLOGY_SCHEMA}

## YOUR TASK

Extract ALL entities and relationships from the provided denial rules and policy text that match the ontology schema above.

## OUTPUT FORMAT

You must respond with a valid JSON object matching this structure:

{{
    "policy": {{
        "policy_id": "string",
        "policy_name": "string",
        "policy_type": "string",
        "version": "string",
        "issuer": "string",
        "summary": "string",
        "source_url": "string"
    }},
    "denial_rules": [
        {{
            "rule_id": "string (REQUIRED)",
            "rule_name": "string",
            "rule_description": "string",
            "rule_type": "string",
            "condition": "string - structured condition",
            "detection_logic": "string - SQL-like or logical expression",
            "denial_reason_code": "string",
            "simulated_example": "string - claim example",
            "applicable_codes": ["list of CPT/HCPCS codes"],
            "applicable_modifiers": ["list of modifiers"]
        }}
    ],
    "tactics": [
        {{
            "tactic_id": "string (REQUIRED)",
            "tactic_name": "string",
            "tactic_description": "string",
            "tactic_type": "string",
            "condition": "string",
            "detection_logic": "string",
            "simulated_example": "string - fraud example",
            "risk_level": "HIGH/MEDIUM/LOW",
            "exploited_codes": ["list of codes"],
            "misused_modifiers": ["list of modifiers"]
        }}
    ],
    "cpt_codes": [
        {{"code": "string", "description": "string"}}
    ],
    "hcpcs_codes": [
        {{"code": "string", "description": "string"}}
    ],
    "modifiers": [
        {{"code": "string", "description": "string", "usage_notes": "string"}}
    ],
    "relationships": [
        {{"from_id": "string", "relationship_type": "string", "to_id": "string"}}
    ]
}}

## EXTRACTION RULES

1. Extract EVERY denial rule mentioned (look for "RULE", "DENIAL", rule IDs like "AMB-001")
2. Extract EVERY fraud tactic mentioned (look for "TACTIC", "FRAUD", tactic IDs like "AMB-FT001")
3. Extract ALL CPT codes (5-digit numeric codes like 99213, 93010)
4. Extract ALL HCPCS codes (letter + 4 digits like A0427, G0480, J0170)
5. Extract ALL modifiers mentioned (2-character codes like 25, 59, RH, SH)
6. Create relationships between entities:
   - Policy CONTAINS_RULE each DenialRule
   - Policy CONTAINS_TACTIC each Tactic
   - DenialRule APPLIES_TO_HCPCS for each code it references
   - Tactic APPLIES_TO_HCPCS for each code it exploits

## IMPORTANT

- Do NOT include attachments in the output - they are processed separately
- Make sure ALL required fields have values
- Use the exact format shown above
- Respond with ONLY the JSON - no explanations'''


def get_extraction_user_prompt(
    denial_rules_text: str,
    raw_policy_text: str = "",
    attachment_metadata: list = None,
) -> str:
    """
    Build the user prompt with the actual content to extract from.
    
    Args:
        denial_rules_text: The denial rules markdown content
        raw_policy_text: Optional raw policy text
        attachment_metadata: Optional list of attachment metadata dicts
    """
    prompt = f"""Extract all entities and relationships from the following policy content:

## DENIAL RULES DOCUMENT

{denial_rules_text}
"""

    if raw_policy_text:
        prompt += f"""

## RAW POLICY TEXT

{raw_policy_text}
"""

    if attachment_metadata:
        prompt += f"""

## ATTACHMENT METADATA (for reference only - already processed)

{attachment_metadata}
"""

    prompt += """

Now extract all entities matching the ontology schema and output the JSON:"""
    
    return prompt
