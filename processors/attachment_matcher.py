"""
Attachment Matcher - Matches policy text references to processed attachments

Uses LLM-generated attachment metadata to intelligently match policy text
references like "See Bundled Codes list" to the correct attachment file.
"""
import json
from typing import List, Dict, Optional, Any
from dataclasses import dataclass
import pandas as pd
from pathlib import Path

from langchain_anthropic import ChatAnthropic
from langchain_core.messages import SystemMessage, HumanMessage

import sys
sys.path.append(str(Path(__file__).parent.parent))

from config import ANTHROPIC_API_KEY, CLAUDE_MODEL


@dataclass
class AttachmentMatch:
    """Result of matching a policy reference to an attachment"""
    reference_text: str  # Original reference from policy
    attachment_id: str  # Matched attachment ID
    attachment_name: str  # LLM-generated name
    file_path: str  # Path to attachment file
    data_type: str  # Type (bundled_codes, code_list, modifier_list)
    confidence: float  # Match confidence 0-1
    codes: List[str]  # Extracted codes from attachment
    

class AttachmentMatcher:
    """
    Matches policy text references to attachment files using LLM metadata.
    """
    
    def __init__(self, llm: Optional[ChatAnthropic] = None):
        """Initialize with optional LLM"""
        self.llm = llm or ChatAnthropic(
            model=CLAUDE_MODEL,
            api_key=ANTHROPIC_API_KEY,
            max_tokens=2048,
            temperature=0.0,
        )
    
    def match_references(
        self,
        references: List[str],
        attachment_metadata: List[Dict[str, Any]],
    ) -> List[AttachmentMatch]:
        """
        Match policy text references to attachment metadata.
        
        Args:
            references: List of reference texts from policy (e.g., "Bundled Codes list")
            attachment_metadata: List of attachment metadata dicts from AttachmentProcessor
            
        Returns:
            List of AttachmentMatch objects
        """
        if not references or not attachment_metadata:
            return []
        
        matches = []
        
        # Build attachment summary for LLM
        att_summary = self._build_attachment_summary(attachment_metadata)
        
        # Match each reference
        for ref_text in references:
            match = self._match_single_reference(ref_text, attachment_metadata, att_summary)
            if match:
                matches.append(match)
        
        return matches
    
    def _build_attachment_summary(self, metadata: List[Dict[str, Any]]) -> str:
        """Build a summary of attachments for LLM matching"""
        lines = []
        for att in metadata:
            lines.append(f"- ID: {att.get('attachment_id')}")
            lines.append(f"  Name: {att.get('attachment_name')}")
            lines.append(f"  Type: {att.get('data_type')}")
            lines.append(f"  Description: {att.get('attachment_description', 'N/A')}")
            lines.append("")
        return '\n'.join(lines)
    
    def _match_single_reference(
        self,
        ref_text: str,
        metadata: List[Dict[str, Any]],
        att_summary: str,
    ) -> Optional[AttachmentMatch]:
        """Match a single reference to an attachment"""
        
        # Use LLM to find best match
        system_prompt = """You are a healthcare policy analyst. Match the policy text reference to the best matching attachment.

Respond with ONLY a JSON object:
{
    "matched_attachment_id": "ATT-xxx-xxx or null if no match",
    "confidence": 0.0 to 1.0,
    "reasoning": "brief explanation"
}

If no attachment matches well, set matched_attachment_id to null and confidence to 0."""

        user_prompt = f"""Policy text reference: "{ref_text}"

Available attachments:
{att_summary}

Which attachment best matches this reference?"""

        try:
            response = self.llm.invoke([
                SystemMessage(content=system_prompt),
                HumanMessage(content=user_prompt),
            ])
            
            # Parse response
            content = response.content.strip()
            if "```json" in content:
                content = content.split("```json")[1].split("```")[0]
            elif "```" in content:
                content = content.split("```")[1].split("```")[0]
            
            result = json.loads(content)
            
            matched_id = result.get("matched_attachment_id")
            confidence = result.get("confidence", 0.0)
            
            if not matched_id or confidence < 0.3:
                return None
            
            # Find the matched attachment
            matched_att = None
            for att in metadata:
                if att.get("attachment_id") == matched_id:
                    matched_att = att
                    break
            
            if not matched_att:
                return None
            
            # Extract codes from attachment
            codes = self._extract_codes_from_attachment(matched_att)
            
            return AttachmentMatch(
                reference_text=ref_text,
                attachment_id=matched_id,
                attachment_name=matched_att.get("attachment_name", ""),
                file_path=matched_att.get("file_path", ""),
                data_type=matched_att.get("data_type", "other"),
                confidence=confidence,
                codes=codes,
            )
            
        except Exception as e:
            print(f"[WARN] Error matching reference '{ref_text}': {e}")
            return None
    
    def _extract_codes_from_attachment(self, attachment: Dict[str, Any]) -> List[str]:
        """Extract code values from attachment data"""
        codes = []
        
        # Try to get codes from first_3_rows or first_10_rows
        rows = attachment.get("first_3_rows") or attachment.get("first_10_rows") or []
        
        # Look for code column
        code_columns = ["Code", "code", "CODE", "HCPCS", "CPT", "hcpcs", "cpt"]
        
        for row in rows:
            for col in code_columns:
                if col in row:
                    value = str(row[col]).strip()
                    if value and value != "nan":
                        codes.append(value)
        
        # If no codes found in sample, try to read from file
        if not codes:
            file_path = attachment.get("file_path", "")
            if file_path:
                codes = self._read_codes_from_file(file_path)
        
        return codes
    
    def _read_codes_from_file(self, file_path: str) -> List[str]:
        """Read codes from attachment file"""
        codes = []
        
        try:
            path = Path(file_path)
            if not path.exists():
                # Try relative to code directory
                base_path = Path(__file__).parent.parent
                path = base_path / file_path
            
            if not path.exists():
                return codes
            
            # Read file
            if path.suffix.lower() == ".csv":
                df = pd.read_csv(path)
            elif path.suffix.lower() in [".xlsx", ".xls"]:
                df = pd.read_excel(path)
            else:
                return codes
            
            # Find code column
            code_columns = ["Code", "code", "CODE", "HCPCS", "CPT", "hcpcs", "cpt"]
            for col in code_columns:
                if col in df.columns:
                    codes = df[col].dropna().astype(str).tolist()
                    break
            
        except Exception as e:
            print(f"[WARN] Error reading codes from {file_path}: {e}")
        
        return codes
    
    def get_codes_for_rule(
        self,
        rule_text: str,
        attachment_metadata: List[Dict[str, Any]],
        inline_codes: List[str],
    ) -> Dict[str, Any]:
        """
        Get all codes relevant to a denial rule/tactic.
        
        Returns dict with:
        - inline_codes: Codes directly in rule text
        - attachment_codes: Dict of attachment_id -> codes
        - all_codes: Combined list
        """
        result = {
            "inline_codes": inline_codes,
            "attachment_codes": {},
            "all_codes": list(inline_codes),
        }
        
        # Check if rule text references any attachments
        for att in attachment_metadata:
            att_name = att.get("attachment_name", "").lower()
            att_desc = att.get("attachment_description", "").lower()
            
            # Simple keyword matching
            keywords = ["bundled", "bundle", "code list", "attachment"]
            
            for keyword in keywords:
                if keyword in rule_text.lower():
                    # Check if attachment is relevant
                    if keyword in att_name or keyword in att_desc:
                        codes = self._extract_codes_from_attachment(att)
                        if codes:
                            result["attachment_codes"][att.get("attachment_id")] = {
                                "name": att.get("attachment_name"),
                                "path": att.get("file_path"),
                                "codes": codes,
                            }
                            result["all_codes"].extend(codes)
        
        # Deduplicate
        result["all_codes"] = list(set(result["all_codes"]))
        
        return result


# =============================================================================
# CLI Usage
# =============================================================================

if __name__ == "__main__":
    import sys
    
    # Test with sample data
    sample_metadata = [
        {
            "attachment_id": "ATT-TEST-001",
            "attachment_name": "Ambulance Bundled Codes List",
            "attachment_description": "HCPCS codes bundled with ambulance transport",
            "data_type": "bundled_codes",
            "file_path": "kg/attachments/TEST/bundled_codes.csv",
            "first_3_rows": [
                {"Code": "E0424", "Description": "Oxygen"},
                {"Code": "J0170", "Description": "Epinephrine"},
            ],
        },
        {
            "attachment_id": "ATT-TEST-002",
            "attachment_name": "Origin Destination Modifiers",
            "attachment_description": "Two-character ambulance modifiers",
            "data_type": "modifier_list",
            "file_path": "kg/attachments/TEST/modifiers.csv",
        },
    ]
    
    sample_references = [
        "Ambulance Bundled Codes list",
        "origin destination modifier",
    ]
    
    matcher = AttachmentMatcher()
    matches = matcher.match_references(sample_references, sample_metadata)
    
    print("Matches:")
    for m in matches:
        print(f"  '{m.reference_text}' -> {m.attachment_id} ({m.confidence:.2f})")
        print(f"    Name: {m.attachment_name}")
        print(f"    Codes: {m.codes[:5]}...")
