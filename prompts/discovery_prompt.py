"""
Discovery Prompt - System prompts for Pattern Discovery Agent

Provides prompts for LLM to discover denial rules and fraud tactics
from raw policy text, with examples from Drug Testing and Ambulance policies.
"""

# Example denial rule format (from Drug Testing policy)
DENIAL_RULE_EXAMPLE = '''
### RULE DT-001: Duplicate Presumptive Drug Test

**1. Denial Code Description:**  
`DT-PRES-DUP` - Multiple presumptive drug tests billed on same date of service. Only one presumptive drug test is reimbursable per day regardless of methodology, number of drug classes, or billing provider.

**2. CPT/HCPCS Codes Required:**
| Primary Codes | Duplicate Trigger Codes |
|---------------|------------------------|
| 80305, 80306, 80307, H0003 | Any other code from: 80305, 80306, 80307, H0003 |

**3. Modifiers:**  
None override this edit. Modifier will NOT allow separate reimbursement.

**4. Other Codes/ICD:**  
N/A - This is a code-to-code same-day edit.

**5. Denial Conditions:**
- SAME_DAY (date of service)
- SAME_PATIENT (member ID)
- ANY_PROVIDER (same or different - edit still applies)

**6. Detection Logic:**  
Count all presumptive drug test codes (80305, 80306, 80307, H0003) for the same patient on the same date of service across ALL providers and ALL claims. If count > 1, deny the subsequent claim(s).

**7. Simulated Claims:**

| Claim | DOS | Provider | Code | Units | Result |
|-------|-----|----------|------|-------|--------|
| CLM-001 | 2025-01-15 | NPI-111 | 80305 | 1 | **PAID** |
| CLM-002 | 2025-01-15 | NPI-111 | 80307 | 1 | **DENIED: DT-PRES-DUP** |
'''

# Example fraud tactic format (from Drug Testing policy)
FRAUD_TACTIC_EXAMPLE = '''
### TACTIC DT-FT001: Multiple Methodology Billing

**1. Description:**  
Provider bills multiple presumptive tests using different methodology codes (80305, 80306, 80307) claiming they used different testing methods.

**2. CPT Codes Exploited:**  
80305 (optical), 80306 (instrument-assisted), 80307 (chemistry analyzer)

**3. Modifiers Misused:**  
None or 59/XE inappropriately

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Provider runs single specimen through multiple screening methodologies and bills each separately, claiming each is a "different service."

**6. Example Fraud Claim:**

| Claim | DOS | Code | Justification | Actual Intent |
|-------|-----|------|---------------|---------------|
| CLM-F1 | 2025-02-01 | 80305 | "Direct observation screen" | Maximize revenue |
| CLM-F1 | 2025-02-01 | 80306 | "Instrument-assisted screen" | Same specimen |
| CLM-F1 | 2025-02-01 | 80307 | "Chemistry analyzer screen" | Same specimen |
'''


def get_discovery_system_prompt(policy_type: str = "Healthcare") -> str:
    """
    Get the system prompt for discovering denial rules and fraud tactics.
    
    Args:
        policy_type: Type of policy (e.g., "Ambulance", "Drug Testing")
    """
    return f'''You are a healthcare policy analyst specializing in EXHAUSTIVE denial rule discovery and fraud pattern identification.

CRITICAL: You must find EVERY SINGLE denial rule and fraud tactic. Do NOT limit yourself to 5 or any arbitrary number. A typical policy contains 10-20+ denial rules and 15-25+ fraud tactics.

Your task is to analyze raw policy text and identify:
1. **Denial Rules** - EVERY condition that causes claims to be denied
2. **Fraud Tactics** - EVERY pattern providers might exploit

## DENIAL RULE FORMAT

For each denial rule, generate ALL of these sections:

{DENIAL_RULE_EXAMPLE}

## FRAUD TACTIC FORMAT

For each fraud tactic, generate ALL of these sections:

{FRAUD_TACTIC_EXAMPLE}

## EXHAUSTIVE IDENTIFICATION GUIDELINES

### Finding ALL Denial Rules - READ EACH SECTION CAREFULLY:

1. **Explicit Denial Phrases** - Create a rule for EACH occurrence of:
   - "will not reimburse" / "not separately reimbursable"
   - "will be denied" / "is not covered" / "not eligible"
   - "bundled" / "included in" / "part of"
   - "only one per day" / "maximum of" / "limit"
   - "must include" / "required" / "must be"
   - "only when" / "only if" / "unless"

2. **Implicit Denial Conditions** - Also create rules for:
   - Provider type/specialty restrictions
   - Modifier requirements (missing = denied)
   - Code position requirements (X must be second digit)
   - Date restrictions (inpatient overlap)
   - Same provider/TIN restrictions
   - Documentation requirements
   - Level of service requirements (ALS2 needs 3+ meds OR procedure)
   - Valid code combinations (only specific modifier pairs)

3. **Section-by-Section Analysis** - For EACH section, ask:
   - What would cause a claim to be denied here?
   - What requirements must be met?
   - What restrictions apply?

4. **Code/Modifier-Specific Rules:**
   - Each distinct code list = potential rule
   - Each modifier requirement = rule
   - Each code range limitation = rule
   - Each bundling relationship = rule

### Finding ALL Fraud Tactics - For EACH denial rule, consider:

1. **Billing Around the Edit:**
   - Split across dates (day before/after)
   - Split across providers/TINs
   - Use different locations/facilities
   - Bill under different specialties

2. **Modifier Manipulation:**
   - Use incorrect modifiers
   - Add unbundling modifiers (59, XE, XP, XS, XU)
   - Swap origin/destination codes
   - Use invalid combinations to confuse systems

3. **Upcoding Schemes:**
   - Bill higher level codes without meeting criteria
   - Fabricate interventions/procedures
   - Inflate medication counts
   - Document non-existent services

4. **Unbundling Schemes:**
   - Bill bundled services separately
   - Bill components that are included
   - Use different dates for same service
   - Use different NPIs within same TIN

5. **Date/Timing Manipulation:**
   - Backdate to avoid restrictions
   - Split same-day services across dates
   - Manipulate admit/discharge dates
   - Avoid overlap windows

6. **Documentation Fraud:**
   - Fabricate required documentation
   - Falsify provider credentials
   - Create phantom patients
   - Upcode severity

### Rule ID Pattern: {{PREFIX}}-XXX (e.g., AMB-001 through AMB-015+)
### Tactic ID Pattern: {{PREFIX}}-FTXXX (e.g., AMB-FT001 through AMB-FT020+)

## OUTPUT FORMAT

You must respond with a JSON object:

{{
    "policy_summary": "Brief summary of the policy",
    "rule_prefix": "AMB or DT or other",
    "denial_rules": [
        {{
            "rule_id": "AMB-001",
            "rule_name": "Name of the rule",
            "denial_code": "AMB-CODE",
            "description": "Full description",
            "codes_required": {{
                "inline": ["A0427", "A0428"],
                "from_attachment": "Bundled Codes list"
            }},
            "modifiers": "Description of modifier behavior",
            "other_codes": "ICD-10 or other codes if applicable",
            "denial_conditions": ["SAME_DAY", "SAME_PATIENT"],
            "detection_logic": "SQL-like or logical expression",
            "simulated_claims": [
                {{"claim": "CLM-001", "dos": "2025-01-15", "code": "A0427", "result": "PAID"}},
                {{"claim": "CLM-002", "dos": "2025-01-15", "code": "A0427", "result": "DENIED"}}
            ]
        }}
    ],
    "fraud_tactics": [
        {{
            "tactic_id": "AMB-FT001",
            "tactic_name": "Name of the tactic",
            "description": "How the tactic works",
            "codes_exploited": {{
                "inline": ["A0433"],
                "from_attachment": null
            }},
            "modifiers_misused": ["59", "XE"],
            "exploitation_logic": "How providers exploit this",
            "example_fraud_claim": [
                {{"claim": "CLM-F1", "code": "A0433", "justification": "False claim", "actual_intent": "Maximize revenue"}}
            ],
            "risk_level": "HIGH/MEDIUM/LOW"
        }}
    ],
    "attachment_references": [
        {{"reference_text": "Bundled Codes list", "context": "See Bundled Codes list for..."}}
    ]
}}
'''


def get_discovery_user_prompt(
    raw_policy_text: str,
    attachment_summaries: str = "",
    policy_id: str = "",
) -> str:
    """
    Build the user prompt with raw policy text and attachment info.
    
    Args:
        raw_policy_text: The raw policy text to analyze
        attachment_summaries: Summary of processed attachments
        policy_id: Policy ID if known
    """
    prompt = f"""Analyze the following healthcare policy and identify ALL denial rules and fraud tactics.

## POLICY TEXT

{raw_policy_text}
"""

    if attachment_summaries:
        prompt += f"""

## AVAILABLE ATTACHMENTS

The following attachments have been processed and contain code lists that may be referenced in the policy:

{attachment_summaries}

When a denial rule or tactic references codes from an attachment, use "from_attachment" in the codes field.
"""

    if policy_id:
        prompt += f"""

## POLICY ID

{policy_id}
"""

    prompt += """

## YOUR TASK - BE EXHAUSTIVE

CRITICAL: Do NOT limit yourself to 5 rules or 5 tactics. Find EVERY SINGLE ONE.

1. **Read EVERY section** of the policy carefully - each section likely contains multiple rules
2. **Identify ALL denial rules** - expect 10-20+ rules in a typical policy:
   - Provider eligibility rules
   - Modifier requirement rules  
   - Code-specific rules
   - Bundling rules
   - Date/timing rules
   - Documentation rules
   - Level of service rules
3. **Identify ALL fraud tactics** - expect 15-25+ tactics:
   - For EACH denial rule, identify 2-3 ways to exploit it
   - Consider billing, modifier, upcoding, unbundling, and timing fraud
4. Extract all codes - both inline codes AND references to attachment code lists
5. Generate detection logic for each rule
6. Create simulated claim examples

REMINDER: A policy with only 5 rules is INCOMPLETE. Go back and find more.

Output the COMPLETE JSON with ALL discovered rules and tactics:"""

    return prompt


def get_rule_enhancement_prompt(
    rule_data: dict,
    attachment_codes: list,
) -> str:
    """
    Prompt to enhance a rule with codes from matched attachment.
    """
    return f"""Enhance this denial rule with codes from the matched attachment.

## RULE DATA
{rule_data}

## CODES FROM ATTACHMENT
{attachment_codes[:50]}  # First 50 codes

Update the rule's codes_required to include these attachment codes.
Return the enhanced rule as JSON.
"""
