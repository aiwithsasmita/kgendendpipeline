"""
Pattern Discovery - Main orchestrator for discovering denial rules and fraud tactics

This module:
1. Processes all attachments using AttachmentProcessor
2. Parses raw policy text using PolicyParser
3. Uses LLM to discover denial rules and fraud tactics
4. Links codes from attachments to discovered rules
5. Outputs structured data for markdown generation
"""
import json
from typing import List, Dict, Any, Optional
from pathlib import Path
from dataclasses import dataclass, field

from langchain_anthropic import ChatAnthropic
from langchain_core.messages import SystemMessage, HumanMessage

import sys
sys.path.append(str(Path(__file__).parent.parent))

from config import (
    ANTHROPIC_API_KEY,
    CLAUDE_MODEL,
    CLAUDE_MAX_TOKENS,
)
from processors.attachment_processor import AttachmentProcessor
from processors.policy_parser import PolicyParser, ParsedPolicy
from processors.attachment_matcher import AttachmentMatcher
from prompts.discovery_prompt import get_discovery_system_prompt, get_discovery_user_prompt


@dataclass
class DiscoveredRule:
    """A discovered denial rule"""
    rule_id: str
    rule_name: str
    denial_code: str
    description: str
    codes_inline: List[str] = field(default_factory=list)
    codes_from_attachment: Optional[str] = None
    attachment_codes: List[str] = field(default_factory=list)
    attachment_path: Optional[str] = None
    modifiers: str = ""
    other_codes: str = ""
    denial_conditions: List[str] = field(default_factory=list)
    detection_logic: str = ""
    simulated_claims: List[Dict[str, Any]] = field(default_factory=list)


@dataclass
class DiscoveredTactic:
    """A discovered fraud tactic"""
    tactic_id: str
    tactic_name: str
    description: str
    codes_inline: List[str] = field(default_factory=list)
    codes_from_attachment: Optional[str] = None
    attachment_codes: List[str] = field(default_factory=list)
    attachment_path: Optional[str] = None
    modifiers_misused: List[str] = field(default_factory=list)
    exploitation_logic: str = ""
    example_claims: List[Dict[str, Any]] = field(default_factory=list)
    risk_level: str = "MEDIUM"


@dataclass
class DiscoveryResult:
    """Complete result of pattern discovery"""
    policy_id: str
    policy_name: str
    policy_summary: str
    rule_prefix: str
    denial_rules: List[DiscoveredRule] = field(default_factory=list)
    fraud_tactics: List[DiscoveredTactic] = field(default_factory=list)
    attachments: List[Dict[str, Any]] = field(default_factory=list)
    attachment_references: List[Dict[str, str]] = field(default_factory=list)
    inline_codes: List[str] = field(default_factory=list)


class PatternDiscovery:
    """
    Main orchestrator for pattern discovery.
    
    Workflow:
    1. Process all attachment files (generate LLM metadata)
    2. Parse raw policy text (extract sections, codes, attachment refs)
    3. Call LLM to discover denial rules and fraud tactics
    4. Match attachment references to processed attachments
    5. Link codes from attachments to rules/tactics
    6. Return structured result
    """
    
    def __init__(self, llm: Optional[ChatAnthropic] = None):
        """Initialize with optional LLM"""
        self.llm = llm or ChatAnthropic(
            model=CLAUDE_MODEL,
            api_key=ANTHROPIC_API_KEY,
            max_tokens=CLAUDE_MAX_TOKENS,
            temperature=0.0,
        )
        self.attachment_processor = AttachmentProcessor(self.llm)
        self.policy_parser = PolicyParser()
        self.attachment_matcher = AttachmentMatcher(self.llm)
    
    def discover(
        self,
        raw_policy_text: str,
        attachment_files: List[str],
        policy_id: str = "",
    ) -> DiscoveryResult:
        """
        Run full pattern discovery pipeline.
        
        Args:
            raw_policy_text: Raw text extracted from policy PDF
            attachment_files: List of paths to attachment files (CSV/Excel)
            policy_id: Policy ID (will be extracted from text if not provided)
            
        Returns:
            DiscoveryResult with all discovered rules and tactics
        """
        print("\n" + "=" * 60)
        print("PATTERN DISCOVERY AGENT")
        print("=" * 60)
        
        # Step 1: Process all attachments
        print("\n[1/4] Processing attachments...")
        attachment_metadata = self._process_attachments(attachment_files, policy_id)
        print(f"  Processed {len(attachment_metadata)} attachments")
        
        # Step 2: Parse raw policy text
        print("\n[2/4] Parsing policy text...")
        parsed = self.policy_parser.parse(raw_policy_text)
        policy_id = policy_id or parsed.policy_id or "UNKNOWN"
        print(f"  Policy ID: {policy_id}")
        print(f"  Sections: {len(parsed.sections)}")
        print(f"  Inline codes found: {len(parsed.all_codes)}")
        print(f"  Attachment refs: {len(parsed.all_attachment_refs)}")
        
        # Step 3: Discover rules and tactics using LLM
        print("\n[3/4] Discovering denial rules and fraud tactics...")
        discovery_data = self._discover_patterns(raw_policy_text, attachment_metadata, policy_id)
        
        # Step 4: Link attachment codes to rules/tactics
        print("\n[4/4] Linking attachment codes...")
        result = self._build_result(discovery_data, attachment_metadata, parsed, policy_id)
        
        print(f"\n[OK] Discovery complete!")
        print(f"  Denial Rules: {len(result.denial_rules)}")
        print(f"  Fraud Tactics: {len(result.fraud_tactics)}")
        
        return result
    
    def _process_attachments(
        self,
        attachment_files: List[str],
        policy_id: str,
    ) -> List[Dict[str, Any]]:
        """Process all attachment files using AttachmentProcessor"""
        metadata = []
        
        for i, file_path in enumerate(attachment_files, 1):
            try:
                attachment = self.attachment_processor.process(
                    file_path=file_path,
                    policy_id=policy_id or "UNKNOWN",
                    attachment_seq=i,
                )
                metadata.append(attachment.model_dump(mode="json"))
                print(f"    [{i}] {attachment.attachment_name} ({attachment.data_type})")
            except Exception as e:
                print(f"    [{i}] Error processing {file_path}: {e}")
        
        return metadata
    
    def _discover_patterns(
        self,
        raw_text: str,
        attachment_metadata: List[Dict[str, Any]],
        policy_id: str,
    ) -> Dict[str, Any]:
        """Use LLM to discover denial rules and fraud tactics"""
        
        # Build attachment summary for prompt
        att_summary = self._build_attachment_summary(attachment_metadata)
        
        # Get prompts
        system_prompt = get_discovery_system_prompt()
        user_prompt = get_discovery_user_prompt(raw_text, att_summary, policy_id)
        
        try:
            response = self.llm.invoke([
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
            
            return json.loads(content)
            
        except json.JSONDecodeError as e:
            print(f"  [ERROR] JSON parse error: {e}")
            print(f"  Response preview: {response.content[:500]}...")
            return {"denial_rules": [], "fraud_tactics": [], "policy_summary": ""}
        except Exception as e:
            print(f"  [ERROR] Discovery error: {e}")
            return {"denial_rules": [], "fraud_tactics": [], "policy_summary": ""}
    
    def _build_attachment_summary(self, metadata: List[Dict[str, Any]]) -> str:
        """Build summary of attachments for LLM prompt"""
        if not metadata:
            return "No attachments available."
        
        lines = []
        for att in metadata:
            lines.append(f"Attachment: {att.get('attachment_name', 'Unknown')}")
            lines.append(f"  ID: {att.get('attachment_id')}")
            lines.append(f"  Type: {att.get('data_type')}")
            lines.append(f"  Description: {att.get('attachment_description', 'N/A')}")
            lines.append(f"  Rows: {att.get('row_count', 0)}")
            
            # Show sample codes
            rows = att.get("first_3_rows") or att.get("first_10_rows") or []
            if rows:
                sample_codes = []
                for row in rows[:3]:
                    for key in ["Code", "code", "CODE"]:
                        if key in row:
                            sample_codes.append(str(row[key]))
                if sample_codes:
                    lines.append(f"  Sample codes: {', '.join(sample_codes)}")
            lines.append("")
        
        return '\n'.join(lines)
    
    def _build_result(
        self,
        discovery_data: Dict[str, Any],
        attachment_metadata: List[Dict[str, Any]],
        parsed: ParsedPolicy,
        policy_id: str,
    ) -> DiscoveryResult:
        """Build final DiscoveryResult with linked attachment codes"""
        
        result = DiscoveryResult(
            policy_id=policy_id,
            policy_name=parsed.policy_name or discovery_data.get("policy_name", "Unknown Policy"),
            policy_summary=discovery_data.get("policy_summary", ""),
            rule_prefix=discovery_data.get("rule_prefix", "RULE"),
            attachments=attachment_metadata,
            attachment_references=discovery_data.get("attachment_references", []),
            inline_codes=[c.code for c in parsed.all_codes],
        )
        
        # Process denial rules
        for rule_data in discovery_data.get("denial_rules", []):
            rule = self._build_rule(rule_data, attachment_metadata)
            result.denial_rules.append(rule)
        
        # Process fraud tactics
        for tactic_data in discovery_data.get("fraud_tactics", []):
            tactic = self._build_tactic(tactic_data, attachment_metadata)
            result.fraud_tactics.append(tactic)
        
        return result
    
    def _build_rule(
        self,
        rule_data: Dict[str, Any],
        attachment_metadata: List[Dict[str, Any]],
    ) -> DiscoveredRule:
        """Build DiscoveredRule with linked attachment codes"""
        
        codes_info = rule_data.get("codes_required", {})
        inline_codes = codes_info.get("inline", [])
        from_attachment = codes_info.get("from_attachment")
        
        rule = DiscoveredRule(
            rule_id=rule_data.get("rule_id", ""),
            rule_name=rule_data.get("rule_name", ""),
            denial_code=rule_data.get("denial_code", ""),
            description=rule_data.get("description", ""),
            codes_inline=inline_codes,
            codes_from_attachment=from_attachment,
            modifiers=rule_data.get("modifiers", ""),
            other_codes=rule_data.get("other_codes", ""),
            denial_conditions=rule_data.get("denial_conditions", []),
            detection_logic=rule_data.get("detection_logic", ""),
            simulated_claims=rule_data.get("simulated_claims", []),
        )
        
        # Link attachment codes if referenced
        if from_attachment:
            matched = self._find_matching_attachment(from_attachment, attachment_metadata)
            if matched:
                rule.attachment_codes = matched.get("codes", [])
                rule.attachment_path = matched.get("file_path", "")
        
        return rule
    
    def _build_tactic(
        self,
        tactic_data: Dict[str, Any],
        attachment_metadata: List[Dict[str, Any]],
    ) -> DiscoveredTactic:
        """Build DiscoveredTactic with linked attachment codes"""
        
        codes_info = tactic_data.get("codes_exploited", {})
        inline_codes = codes_info.get("inline", []) if isinstance(codes_info, dict) else []
        from_attachment = codes_info.get("from_attachment") if isinstance(codes_info, dict) else None
        
        tactic = DiscoveredTactic(
            tactic_id=tactic_data.get("tactic_id", ""),
            tactic_name=tactic_data.get("tactic_name", ""),
            description=tactic_data.get("description", ""),
            codes_inline=inline_codes,
            codes_from_attachment=from_attachment,
            modifiers_misused=tactic_data.get("modifiers_misused", []),
            exploitation_logic=tactic_data.get("exploitation_logic", ""),
            example_claims=tactic_data.get("example_fraud_claim", []),
            risk_level=tactic_data.get("risk_level", "MEDIUM"),
        )
        
        # Link attachment codes if referenced
        if from_attachment:
            matched = self._find_matching_attachment(from_attachment, attachment_metadata)
            if matched:
                tactic.attachment_codes = matched.get("codes", [])
                tactic.attachment_path = matched.get("file_path", "")
        
        return tactic
    
    def _find_matching_attachment(
        self,
        reference: str,
        attachment_metadata: List[Dict[str, Any]],
    ) -> Optional[Dict[str, Any]]:
        """Find attachment that matches a reference string"""
        
        if not reference:
            return None
        
        reference_lower = reference.lower()
        
        for att in attachment_metadata:
            att_name = att.get("attachment_name", "").lower()
            att_desc = att.get("attachment_description", "").lower()
            
            # Simple keyword matching
            if any(word in att_name or word in att_desc for word in reference_lower.split()):
                # Extract codes from attachment
                codes = []
                rows = att.get("first_3_rows") or att.get("first_10_rows") or []
                for row in rows:
                    for key in ["Code", "code", "CODE", "HCPCS", "CPT"]:
                        if key in row:
                            codes.append(str(row[key]))
                
                return {
                    "attachment_id": att.get("attachment_id"),
                    "name": att.get("attachment_name"),
                    "file_path": att.get("file_path"),
                    "codes": codes,
                }
        
        return None


# =============================================================================
# CLI Usage
# =============================================================================

if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description="Pattern Discovery Agent")
    parser.add_argument("--raw-text", required=True, help="Path to raw policy text file")
    parser.add_argument("--attachments", nargs="*", default=[], help="Paths to attachment files")
    parser.add_argument("--policy-id", default="", help="Policy ID")
    
    args = parser.parse_args()
    
    # Read raw text
    with open(args.raw_text, "r", encoding="utf-8") as f:
        raw_text = f.read()
    
    # Run discovery
    discovery = PatternDiscovery()
    result = discovery.discover(
        raw_policy_text=raw_text,
        attachment_files=args.attachments,
        policy_id=args.policy_id,
    )
    
    # Print summary
    print("\n" + "=" * 60)
    print("DISCOVERY RESULT")
    print("=" * 60)
    print(f"Policy: {result.policy_name}")
    print(f"Summary: {result.policy_summary}")
    print(f"\nDenial Rules ({len(result.denial_rules)}):")
    for rule in result.denial_rules:
        print(f"  {rule.rule_id}: {rule.rule_name}")
        print(f"    Codes: {rule.codes_inline[:5]}...")
        if rule.codes_from_attachment:
            print(f"    From attachment: {rule.codes_from_attachment}")
    
    print(f"\nFraud Tactics ({len(result.fraud_tactics)}):")
    for tactic in result.fraud_tactics:
        print(f"  {tactic.tactic_id}: {tactic.tactic_name} [{tactic.risk_level}]")
