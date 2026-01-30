"""
LangGraph Workflow for Policy Extraction

Implements the three-node workflow:
1. Extraction Node - Applies ontology to extract structured data
2. Validation Node - Validates completeness, fixes missing fields
3. Store Node - Persists to Neo4j and JSON
"""
import json
from typing import Dict, Any, Optional
from datetime import datetime

from langgraph.graph import StateGraph, END
from langchain_anthropic import ChatAnthropic
from langchain_core.messages import SystemMessage, HumanMessage

import sys
from pathlib import Path
sys.path.append(str(Path(__file__).parent.parent))

from config import (
    ANTHROPIC_API_KEY,
    CLAUDE_MODEL,
    CLAUDE_MAX_TOKENS,
    CLAUDE_TEMPERATURE,
    MAX_VALIDATION_RETRIES,
    ENABLE_PROMPT_CACHING,
    BASE_DIR,
)
from graph.state import ExtractionState
from prompts.extraction_prompt import get_extraction_system_prompt, get_extraction_user_prompt
from prompts.validation_prompt import get_validation_system_prompt, get_validation_user_prompt
from tools.neo4j_tool import Neo4jTool
from tools.json_tool import JsonTool
from schemas.ontology_models import (
    ExtractionOutput,
    ValidationReport,
    Policy,
    DenialRule,
    Tactic,
    CPTCode,
    HCPCSCode,
    Modifier,
    Relationship,
    Attachment,
)
from processors.code_validator import CodeValidator


# =============================================================================
# LLM Setup
# =============================================================================

def get_llm() -> ChatAnthropic:
    """Get Claude LLM with prompt caching enabled"""
    extra_headers = {}
    if ENABLE_PROMPT_CACHING:
        extra_headers["anthropic-beta"] = "prompt-caching-2024-07-31"
    
    return ChatAnthropic(
        model=CLAUDE_MODEL,
        api_key=ANTHROPIC_API_KEY,
        max_tokens=CLAUDE_MAX_TOKENS,
        temperature=CLAUDE_TEMPERATURE,
        extra_headers=extra_headers if extra_headers else None,
    )


# =============================================================================
# Node Functions
# =============================================================================

def extraction_node(state: ExtractionState) -> Dict[str, Any]:
    """
    Extraction Node - Apply ontology to extract structured data.
    
    Input: denial_rules_text, raw_policy_text, attachment_metadata
    Output: extracted_json
    """
    print("\n" + "="*60)
    print("EXTRACTION NODE")
    print("="*60)
    
    llm = get_llm()
    
    # Build prompts
    system_prompt = get_extraction_system_prompt()
    user_prompt = get_extraction_user_prompt(
        denial_rules_text=state.denial_rules_text,
        raw_policy_text=state.raw_policy_text,
        attachment_metadata=state.attachment_metadata,
    )
    
    print(f"Extracting from {len(state.denial_rules_text)} chars of denial rules...")
    
    try:
        # Call LLM
        response = llm.invoke([
            SystemMessage(content=system_prompt),
            HumanMessage(content=user_prompt),
        ])
        
        # Parse JSON response
        content = response.content.strip()
        
        # Remove markdown code blocks if present
        if "```json" in content:
            content = content.split("```json")[1].split("```")[0]
        elif "```" in content:
            content = content.split("```")[1].split("```")[0]
        content = content.strip()
        
        extracted = json.loads(content)
        
        # Extract policy_id if not set
        policy_id = state.policy_id
        if not policy_id and extracted.get("policy"):
            policy_id = extracted["policy"].get("policy_id", "")
        
        print(f"[OK] Extracted:")
        print(f"  - Policy: {extracted.get('policy', {}).get('policy_name', 'N/A')}")
        print(f"  - Denial Rules: {len(extracted.get('denial_rules', []))}")
        print(f"  - Tactics: {len(extracted.get('tactics', []))}")
        print(f"  - HCPCS Codes: {len(extracted.get('hcpcs_codes', []))}")
        print(f"  - Modifiers: {len(extracted.get('modifiers', []))}")
        print(f"  - Relationships: {len(extracted.get('relationships', []))}")
        
        return {
            "extracted_json": extracted,
            "policy_id": policy_id,
        }
        
    except json.JSONDecodeError as e:
        print(f"[ERROR] JSON parse error: {e}")
        print(f"Response was: {response.content[:500]}...")
        return {
            "extracted_json": None,
            "validation_errors": [{"error": f"JSON parse error: {e}"}],
        }
    except Exception as e:
        print(f"[ERROR] Extraction error: {e}")
        return {
            "extracted_json": None,
            "validation_errors": [{"error": str(e)}],
        }


def validation_node(state: ExtractionState) -> Dict[str, Any]:
    """
    Validation Node - Check completeness and fix missing fields.
    
    Input: extracted_json, denial_rules_text, raw_policy_text
    Output: validated_json, is_valid, validation_report
    """
    print("\n" + "="*60)
    print("VALIDATION NODE")
    print("="*60)
    
    if not state.extracted_json:
        print("[ERROR] No extracted JSON to validate")
        return {
            "is_valid": False,
            "validation_errors": [{"error": "No extracted JSON"}],
        }
    
    extracted = state.extracted_json
    errors = []
    fixes = []
    
    # Define required fields
    required = {
        "denial_rules": ["rule_id", "rule_name", "condition", "detection_logic", "simulated_example"],
        "tactics": ["tactic_id", "tactic_name", "condition", "detection_logic", "simulated_example"],
        "hcpcs_codes": ["code", "description"],
        "cpt_codes": ["code", "description"],
        "modifiers": ["code", "description"],
    }
    
    # Check each entity type
    for entity_type, fields in required.items():
        entities = extracted.get(entity_type, [])
        for entity in entities:
            entity_id = entity.get(f"{entity_type[:-1]}_id") or entity.get("code") or "unknown"
            for field in fields:
                value = entity.get(field)
                if not value or (isinstance(value, str) and not value.strip()):
                    errors.append({
                        "entity_type": entity_type,
                        "entity_id": entity_id,
                        "field": field,
                        "error": "field is empty or missing",
                    })
    
    print(f"Validation found {len(errors)} issues")
    
    # If errors and we haven't exceeded retries, try to fix
    if errors and state.retry_count < MAX_VALIDATION_RETRIES:
        print(f"Attempting to fix {len(errors)} issues (retry {state.retry_count + 1}/{MAX_VALIDATION_RETRIES})...")
        
        llm = get_llm()
        
        # Build fix prompt
        fix_prompt = f"""Fix the following validation errors by searching the source documents.

ERRORS:
{json.dumps(errors[:10], indent=2)}  # Limit to first 10 errors

SOURCE DOCUMENT:
{state.denial_rules_text[:20000]}  # Truncate if needed

For each error, find the correct value in the source document and provide the fix.
Return JSON:
{{
    "fixes": [
        {{"entity_type": "...", "entity_id": "...", "field": "...", "value": "extracted value"}}
    ]
}}
"""
        
        try:
            response = llm.invoke([
                SystemMessage(content="You are a data validation agent. Extract missing values from source documents."),
                HumanMessage(content=fix_prompt),
            ])
            
            # Parse fixes
            content = response.content.strip()
            if "```json" in content:
                content = content.split("```json")[1].split("```")[0]
            elif "```" in content:
                content = content.split("```")[1].split("```")[0]
            
            fix_data = json.loads(content)
            fixes = fix_data.get("fixes", [])
            
            # Apply fixes
            for fix in fixes:
                entity_type = fix.get("entity_type")
                entity_id = fix.get("entity_id")
                field = fix.get("field")
                value = fix.get("value")
                
                if entity_type and entity_id and field and value:
                    entities = extracted.get(entity_type, [])
                    for entity in entities:
                        eid = entity.get(f"{entity_type[:-1]}_id") or entity.get("code")
                        if eid == entity_id:
                            entity[field] = value
                            print(f"  [FIXED] {entity_type}.{entity_id}.{field}")
            
        except Exception as e:
            print(f"  [ERROR] Fix error: {e}")
        
        return {
            "extracted_json": extracted,
            "validation_fixes": fixes,
            "retry_count": state.retry_count + 1,
            "is_valid": False,
        }
    
    # If no errors or max retries reached
    is_valid = len(errors) == 0
    
    report = {
        "total_nodes": (
            1 +  # policy
            len(extracted.get("denial_rules", [])) +
            len(extracted.get("tactics", [])) +
            len(extracted.get("cpt_codes", [])) +
            len(extracted.get("hcpcs_codes", [])) +
            len(extracted.get("modifiers", []))
        ),
        "errors_found": len(errors),
        "fixed": len(state.validation_fixes),
        "retry_count": state.retry_count,
        "is_valid": is_valid,
        "remaining_errors": errors if not is_valid else [],
    }
    
    if is_valid:
        print("[OK] Validation PASSED")
    else:
        print(f"[WARN] Validation completed with {len(errors)} remaining errors")
    
    return {
        "validated_json": extracted,
        "is_valid": is_valid,
        "validation_report": report,
    }


def code_validation_node(state: ExtractionState) -> Dict[str, Any]:
    """
    Code Validation Node - verify CPT/HCPCS codes exist in source text/attachments.
    
    Input: validated_json, raw_policy_text, attachment_metadata
    Output: codes_valid flag and code_validation_report
    """
    print("\n" + "="*60)
    print("CODE VALIDATION NODE")
    print("="*60)

    if not state.validated_json:
        print("[ERROR] No validated JSON to validate codes against")
        return {
            "codes_valid": False,
            "code_validation_report": {"error": "No validated JSON"},
        }

    validator = CodeValidator()
    source_codes = validator.gather_source_codes(
        raw_policy_text=state.raw_policy_text,
        attachment_metadata=state.attachment_metadata,
        base_dir=BASE_DIR,
    )
    report = validator.validate_extracted_codes(
        extracted_json=state.validated_json,
        source_codes=source_codes,
    )

    if report["invalid_codes"]:
        print(f"[WARN] Code validation found {len(report['invalid_codes'])} invalid codes")
    else:
        print("[OK] Code validation passed")

    return {
        "codes_valid": report.get("is_codes_valid", False),
        "code_validation_report": report,
        "is_valid": state.is_valid and report.get("is_codes_valid", False),
    }


def store_node(state: ExtractionState) -> Dict[str, Any]:
    """
    Store Node - Persist validated data to Neo4j and JSON.
    
    Input: validated_json
    Output: neo4j_stored, json_saved
    """
    print("\n" + "="*60)
    print("STORE NODE")
    print("="*60)
    
    if not state.validated_json:
        print("[ERROR] No validated JSON to store")
        return {"neo4j_stored": False, "json_saved": False}
    
    # Convert to ExtractionOutput
    data = state.validated_json
    
    try:
        # Convert attachment metadata from state into Attachment objects
        attachments = []
        attachment_relationships = []
        policy_id = state.policy_id or data.get("policy", {}).get("policy_id", "UNKNOWN")
        
        for att_meta in state.attachment_metadata:
            try:
                # Convert data_type string to enum if needed
                data_type = att_meta.get("data_type", "other")
                if isinstance(data_type, str):
                    from schemas.ontology_models import AttachmentDataType
                    data_type = AttachmentDataType(data_type)
                
                # Build Attachment object
                attachment = Attachment(
                    attachment_id=att_meta.get("attachment_id"),
                    policy_id=att_meta.get("policy_id"),
                    original_filename=att_meta.get("original_filename", ""),
                    attachment_name=att_meta.get("attachment_name", ""),
                    attachment_description=att_meta.get("attachment_description", ""),
                    file_path=att_meta.get("file_path", ""),
                    data_type=data_type,
                    columns=[],  # Skip columns for Neo4j storage
                    row_count=att_meta.get("row_count", 0),
                    headers_sample=att_meta.get("headers_sample", []),
                    first_3_rows=[],  # Skip sample rows for Neo4j storage
                )
                attachments.append(attachment)
                
                # Create HAS_ATTACHMENT relationship
                attachment_relationships.append(Relationship(
                    from_id=policy_id,
                    relationship_type="HAS_ATTACHMENT",
                    to_id=att_meta.get("attachment_id"),
                ))
                print(f"  [OK] Added attachment: {attachment.attachment_name}")
            except Exception as e:
                print(f"  [WARN] Could not process attachment: {e}")
        
        # Build extraction output
        all_relationships = [Relationship(**r) for r in data.get("relationships", [])]
        all_relationships.extend(attachment_relationships)
        
        extraction = ExtractionOutput(
            policy=Policy(**data.get("policy", {"policy_id": policy_id, "policy_name": "Unknown", "policy_type": "Unknown"})),
            denial_rules=[DenialRule(**r) for r in data.get("denial_rules", [])],
            tactics=[Tactic(**t) for t in data.get("tactics", [])],
            cpt_codes=[CPTCode(**c) for c in data.get("cpt_codes", [])],
            hcpcs_codes=[HCPCSCode(**c) for c in data.get("hcpcs_codes", [])],
            modifiers=[Modifier(**m) for m in data.get("modifiers", [])],
            relationships=all_relationships,
            attachments=attachments,
        )
        
        print(f"  [OK] Total attachments: {len(attachments)}")
        
    except Exception as e:
        print(f"[ERROR] Error building ExtractionOutput: {e}")
        # Try to save raw JSON anyway
        json_tool = JsonTool()
        json_tool.save_raw_json(data, f"extracted_{state.policy_id}.json")
        return {"neo4j_stored": False, "json_saved": True}
    
    # Save to JSON
    json_tool = JsonTool()
    json_tool.save_extraction(extraction, f"extracted_{state.policy_id}.json")
    
    # Save validation report
    if state.validation_report:
        json_tool.save_raw_json(state.validation_report, f"validation_report_{state.policy_id}.json")
    
    # Store in Neo4j
    neo4j_stored = False
    try:
        neo4j_tool = Neo4jTool()
        if neo4j_tool.test_connection():
            neo4j_tool.store_all(extraction)
            neo4j_stored = True
            neo4j_tool.close()
        else:
            print("[WARN] Neo4j not available - skipping database storage")
    except Exception as e:
        print(f"[ERROR] Neo4j storage error: {e}")
    
    return {
        "neo4j_stored": neo4j_stored,
        "json_saved": True,
        "completed_at": datetime.now(),
    }


# =============================================================================
# Routing Functions
# =============================================================================

def should_continue(state: ExtractionState) -> str:
    """
    Determine next step after validation.
    
    If not valid and retries remaining -> extraction
    If valid -> code_validation
    """
    if not state.is_valid and state.retry_count < MAX_VALIDATION_RETRIES:
        print(f"\n-> Routing back to EXTRACTION (retry {state.retry_count + 1})")
        return "extraction"
    
    print(f"\n-> Routing to CODE_VALIDATION (valid={state.is_valid})")
    return "code_validation"


# =============================================================================
# Workflow Builder
# =============================================================================

def create_extraction_workflow() -> StateGraph:
    """
    Create the LangGraph workflow for policy extraction.
    
    Flow:
    extraction → validation → [extraction OR code_validation] → store → END
    """
    workflow = StateGraph(ExtractionState)
    
    # Add nodes
    workflow.add_node("extraction", extraction_node)
    workflow.add_node("validation", validation_node)
    workflow.add_node("code_validation", code_validation_node)
    workflow.add_node("store", store_node)
    
    # Set entry point
    workflow.set_entry_point("extraction")
    
    # Add edges
    workflow.add_edge("extraction", "validation")
    workflow.add_conditional_edges(
        "validation",
        should_continue,
        {
            "extraction": "extraction",
            "code_validation": "code_validation",
        }
    )
    workflow.add_edge("code_validation", "store")
    workflow.add_edge("store", END)
    
    return workflow.compile()


def run_extraction(
    denial_rules_text: str,
    raw_policy_text: str = "",
    attachment_metadata: list = None,
    policy_id: str = "",
) -> ExtractionState:
    """
    Run the extraction workflow.
    
    Args:
        denial_rules_text: Denial rules markdown content
        raw_policy_text: Optional raw policy text
        attachment_metadata: Optional attachment metadata list
        policy_id: Optional policy ID
        
    Returns:
        Final state after workflow completion
    """
    print("\n" + "="*60)
    print("STARTING POLICY EXTRACTION WORKFLOW")
    print("="*60)
    
    # Create initial state
    initial_state = ExtractionState(
        denial_rules_text=denial_rules_text,
        raw_policy_text=raw_policy_text,
        attachment_metadata=attachment_metadata or [],
        policy_id=policy_id,
    )
    
    # Create and run workflow
    workflow = create_extraction_workflow()
    final_state = workflow.invoke(initial_state)
    
    print("\n" + "="*60)
    print("WORKFLOW COMPLETE")
    print("="*60)
    print(f"Valid: {final_state.get('is_valid', False)}")
    print(f"Neo4j stored: {final_state.get('neo4j_stored', False)}")
    print(f"JSON saved: {final_state.get('json_saved', False)}")
    
    return final_state


# =============================================================================
# CLI Usage
# =============================================================================

if __name__ == "__main__":
    # Test with sample data
    sample_rules = """
    # Test Policy - Denial Rules
    
    ## RULE TEST-001: Test Rule
    
    **Description:** Test denial rule
    **Condition:** SAME_DAY
    **Detection Logic:** COUNT > 1
    **Denial Code:** TEST-DUP
    **Simulated Example:** Claim 1 PAID, Claim 2 DENIED
    """
    
    result = run_extraction(
        denial_rules_text=sample_rules,
        policy_id="TEST-001",
    )
    
    print(f"\nResult: {result}")
