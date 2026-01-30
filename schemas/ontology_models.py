"""
Pydantic models matching Neo4j ontology schema for Policy Extraction System.

These models define the structure for:
- Policy documents
- Denial Rules
- Fraud Tactics
- Medical codes (CPT, HCPCS, Modifiers)
- Attachments (Excel/CSV)
- Relationships between entities
"""
from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any
from enum import Enum
from datetime import datetime


# =============================================================================
# Enums
# =============================================================================

class AttachmentDataType(str, Enum):
    """Type of data contained in attachment"""
    CODE_LIST = "code_list"
    MODIFIER_LIST = "modifier_list"
    BUNDLED_CODES = "bundled_codes"
    REFERENCE_TABLE = "reference_table"
    FEE_SCHEDULE = "fee_schedule"
    OTHER = "other"


class RelationshipType(str, Enum):
    """Valid relationship types in the ontology"""
    CONTAINS_RULE = "CONTAINS_RULE"
    CONTAINS_TACTIC = "CONTAINS_TACTIC"
    HAS_ATTACHMENT = "HAS_ATTACHMENT"
    APPLIES_TO_CPT = "APPLIES_TO_CPT"
    APPLIES_TO_HCPCS = "APPLIES_TO_HCPCS"
    APPLIES_TO_CODE = "APPLIES_TO_CODE"
    REQUIRES_MODIFIER = "REQUIRES_MODIFIER"
    REFERENCES = "REFERENCES"
    REFERENCES_ATTACHMENT = "REFERENCES_ATTACHMENT"
    TRIGGERS_TACTIC = "TRIGGERS_TACTIC"
    BUNDLED_WITH = "BUNDLED_WITH"


# =============================================================================
# Attachment Models
# =============================================================================

class ColumnDefinition(BaseModel):
    """Definition of a column in an attachment"""
    name: str = Field(..., description="Column name/header")
    description: str = Field(..., description="What this column contains")
    sample: Optional[str] = Field(None, description="Sample value from this column")


class Attachment(BaseModel):
    """Policy attachment (Excel/CSV) with auto-generated metadata"""
    attachment_id: str = Field(..., description="Unique ID: ATT-{policy_id}-{seq}")
    policy_id: str = Field(..., description="Parent policy ID")
    original_filename: str = Field(..., description="Original file name")
    attachment_name: str = Field(..., description="LLM-generated meaningful name")
    attachment_description: str = Field(..., description="LLM-generated description of contents")
    file_path: str = Field(..., description="Path to file in kg/attachments/")
    data_type: AttachmentDataType = Field(..., description="Type of data in attachment")
    columns: List[ColumnDefinition] = Field(default_factory=list, description="Column definitions")
    row_count: int = Field(..., description="Total number of rows")
    headers_sample: List[str] = Field(default_factory=list, description="Column headers")
    first_3_rows: List[Dict[str, Any]] = Field(default_factory=list, description="Sample data (first 3 rows)")
    created_at: Optional[datetime] = Field(default_factory=datetime.now)


# =============================================================================
# Code Models
# =============================================================================

class CPTCode(BaseModel):
    """Current Procedural Terminology code"""
    code: str = Field(..., description="CPT code (e.g., '99213')")
    description: str = Field(..., description="Full code description")
    relative_value_units: Optional[float] = Field(None, description="RVU value")


class HCPCSCode(BaseModel):
    """Healthcare Common Procedure Coding System code"""
    code: str = Field(..., description="HCPCS code (e.g., 'A0427')")
    description: str = Field(..., description="Full code description")
    level: Optional[int] = Field(None, description="Level 1 or 2")


class Modifier(BaseModel):
    """Procedure modifier"""
    code: str = Field(..., description="Modifier code (e.g., '25', 'RH')")
    description: str = Field(..., description="Modifier description")
    usage_notes: Optional[str] = Field(None, description="Notes on proper usage")


# =============================================================================
# Policy Model
# =============================================================================

class Policy(BaseModel):
    """Insurance policy document"""
    policy_id: str = Field(..., description="Unique policy identifier (e.g., '2026R0123A')")
    policy_name: str = Field(..., description="Policy name/title")
    policy_type: str = Field(..., description="Type (e.g., 'Reimbursement', 'Medical')")
    version: Optional[str] = Field(None, description="Policy version")
    issuer: str = Field(default="UnitedHealthcare", description="Issuing organization")
    effective_date: Optional[str] = Field(None, description="Effective date")
    expiration_date: Optional[str] = Field(None, description="Expiration date")
    extracted_text: Optional[str] = Field(None, description="Full extracted text")
    summary: Optional[str] = Field(None, description="Brief summary")
    source_url: Optional[str] = Field(None, description="Source URL")
    created_at: Optional[datetime] = Field(default_factory=datetime.now)


# =============================================================================
# Denial Rule Model
# =============================================================================

class DenialRule(BaseModel):
    """Denial rule extracted from policy"""
    rule_id: str = Field(..., description="Unique rule ID (e.g., 'AMB-001')")
    rule_name: str = Field(..., description="Rule name")
    rule_description: str = Field(..., description="Detailed description")
    rule_type: str = Field(..., description="Type (e.g., 'Coding', 'Authorization')")
    condition: str = Field(..., description="Trigger condition in structured format")
    detection_logic: str = Field(..., description="Logic for detecting rule violation")
    denial_reason_code: str = Field(..., description="Standard denial code (e.g., 'AMB-PROV')")
    simulated_example: str = Field(..., description="Example claim scenario")
    active: bool = Field(default=True, description="Whether rule is active")
    
    # Related codes (will also be captured in relationships)
    applicable_codes: List[str] = Field(default_factory=list, description="CPT/HCPCS codes this rule applies to")
    applicable_modifiers: List[str] = Field(default_factory=list, description="Modifiers related to this rule")


# =============================================================================
# Tactic Model (Fraud Pattern)
# =============================================================================

class Tactic(BaseModel):
    """Fraud tactic/exploitation pattern"""
    tactic_id: str = Field(..., description="Unique tactic ID (e.g., 'AMB-FT001')")
    tactic_name: str = Field(..., description="Tactic name")
    tactic_description: str = Field(..., description="Detailed description")
    tactic_type: str = Field(default="Fraud", description="Type (e.g., 'Fraud', 'Abuse')")
    condition: str = Field(..., description="Condition when tactic applies")
    detection_logic: str = Field(..., description="Logic for detecting this tactic")
    tactic_reason_code: Optional[str] = Field(None, description="Tactic code")
    simulated_example: str = Field(..., description="Example fraud scenario")
    risk_level: str = Field(default="HIGH", description="Risk level: HIGH, MEDIUM, LOW")
    cost_impact: Optional[float] = Field(None, description="Estimated cost impact")
    action_steps: List[str] = Field(default_factory=list, description="Steps to address")
    active: bool = Field(default=True, description="Whether tactic is active")
    
    # Related codes
    exploited_codes: List[str] = Field(default_factory=list, description="Codes exploited by this tactic")
    misused_modifiers: List[str] = Field(default_factory=list, description="Modifiers misused")


# =============================================================================
# Relationship Model
# =============================================================================

class Relationship(BaseModel):
    """Relationship between two entities"""
    from_id: str = Field(..., description="Source entity ID")
    relationship_type: str = Field(..., description="Type of relationship")
    to_id: str = Field(..., description="Target entity ID")
    properties: Dict[str, Any] = Field(default_factory=dict, description="Relationship properties")


# =============================================================================
# Extraction Output Model
# =============================================================================

class ExtractionOutput(BaseModel):
    """Complete extraction output conforming to ontology"""
    policy: Policy
    denial_rules: List[DenialRule] = Field(default_factory=list)
    tactics: List[Tactic] = Field(default_factory=list)
    cpt_codes: List[CPTCode] = Field(default_factory=list)
    hcpcs_codes: List[HCPCSCode] = Field(default_factory=list)
    modifiers: List[Modifier] = Field(default_factory=list)
    attachments: List[Attachment] = Field(default_factory=list)
    relationships: List[Relationship] = Field(default_factory=list)
    
    def total_nodes(self) -> int:
        """Count total nodes"""
        return (
            1 +  # policy
            len(self.denial_rules) +
            len(self.tactics) +
            len(self.cpt_codes) +
            len(self.hcpcs_codes) +
            len(self.modifiers) +
            len(self.attachments)
        )


# =============================================================================
# Validation Models
# =============================================================================

class ValidationFix(BaseModel):
    """Record of a field that was fixed during validation"""
    node_type: str
    node_id: str
    field: str
    source: str
    original_value: Optional[str] = None
    fixed_value: str
    action: str = "extracted"


class ValidationReport(BaseModel):
    """Report from validation agent"""
    total_nodes: int
    validated: int
    errors_found: int
    fixed: int
    retry_count: int = 0
    fixes: List[ValidationFix] = Field(default_factory=list)
    remaining_errors: List[str] = Field(default_factory=list)
    attachments_processed: int = 0
    is_valid: bool = False
    timestamp: datetime = Field(default_factory=datetime.now)
