"""
LangGraph State Definition for Policy Extraction Workflow

Defines the state that is passed between nodes in the graph.
"""
from typing import Optional, List, Dict, Any
from pydantic import BaseModel, Field
from datetime import datetime


class ExtractionState(BaseModel):
    """
    State shared across all LangGraph nodes.
    
    This state is passed through the workflow:
    Extraction Node → Validation Node → Store Node
    """
    
    # =========================================================================
    # Input Fields
    # =========================================================================
    denial_rules_text: str = Field(
        ...,
        description="Raw markdown content of denial rules document"
    )
    raw_policy_text: str = Field(
        default="",
        description="Raw extracted text from policy PDF"
    )
    attachment_metadata: List[Dict[str, Any]] = Field(
        default_factory=list,
        description="Metadata from processed attachments"
    )
    policy_id: str = Field(
        default="",
        description="Policy ID extracted from content"
    )
    
    # =========================================================================
    # Intermediate Fields
    # =========================================================================
    extracted_json: Optional[Dict[str, Any]] = Field(
        default=None,
        description="Raw JSON output from extraction LLM"
    )
    validation_errors: List[Dict[str, Any]] = Field(
        default_factory=list,
        description="Errors found during validation"
    )
    validation_fixes: List[Dict[str, Any]] = Field(
        default_factory=list,
        description="Fixes applied during validation"
    )
    retry_count: int = Field(
        default=0,
        description="Number of extraction retries"
    )
    
    # =========================================================================
    # Output Fields
    # =========================================================================
    validated_json: Optional[Dict[str, Any]] = Field(
        default=None,
        description="Final validated JSON output"
    )
    validation_report: Optional[Dict[str, Any]] = Field(
        default=None,
        description="Validation report with errors/fixes"
    )
    code_validation_report: Optional[Dict[str, Any]] = Field(
        default=None,
        description="Code-level validation report (CPT/HCPCS vs source)"
    )
    is_valid: bool = Field(
        default=False,
        description="Whether extraction passed validation"
    )
    codes_valid: bool = Field(
        default=False,
        description="Whether codes passed source validation"
    )
    neo4j_stored: bool = Field(
        default=False,
        description="Whether data was stored in Neo4j"
    )
    json_saved: bool = Field(
        default=False,
        description="Whether JSON was saved to file"
    )
    
    # =========================================================================
    # Metadata
    # =========================================================================
    started_at: datetime = Field(
        default_factory=datetime.now,
        description="Workflow start time"
    )
    completed_at: Optional[datetime] = Field(
        default=None,
        description="Workflow completion time"
    )
    
    class Config:
        arbitrary_types_allowed = True
