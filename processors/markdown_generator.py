"""
Markdown Generator - Generates structured markdown output like UHC_Drug_Testing_Denial_Rules.md

Creates markdown with:
- Policy header with metadata
- Code reference tables
- Denial rules with all 7 sections
- Fraud tactics with all 6 sections
- Summary tables
"""
from typing import List, Dict, Any
from pathlib import Path
from datetime import datetime

import sys
sys.path.append(str(Path(__file__).parent.parent))

from processors.pattern_discovery import DiscoveryResult, DiscoveredRule, DiscoveredTactic


class MarkdownGenerator:
    """
    Generates structured markdown from DiscoveryResult.
    Output format matches UHC_Drug_Testing_Denial_Rules.md
    """
    
    def __init__(self):
        pass
    
    def generate(self, result: DiscoveryResult, output_path: str = None) -> str:
        """
        Generate markdown from discovery result.
        
        Args:
            result: DiscoveryResult from PatternDiscovery
            output_path: Optional path to save markdown file
            
        Returns:
            Generated markdown string
        """
        sections = []
        
        # Header
        sections.append(self._generate_header(result))
        
        # Code Reference Tables
        sections.append(self._generate_code_tables(result))
        
        # Denial Rules
        sections.append(self._generate_denial_rules(result))
        
        # Fraud Tactics
        sections.append(self._generate_fraud_tactics(result))
        
        # Summary Tables
        sections.append(self._generate_summary_tables(result))
        
        # Footer
        sections.append(self._generate_footer(result))
        
        markdown = '\n\n'.join(sections)
        
        # Save if path provided
        if output_path:
            with open(output_path, 'w', encoding='utf-8') as f:
                f.write(markdown)
            print(f"[OK] Saved markdown to: {output_path}")
        
        return markdown
    
    def _generate_header(self, result: DiscoveryResult) -> str:
        """Generate markdown header with policy metadata"""
        lines = [
            f"# {result.policy_name} - Denial Rules & Fraud Tactics",
            "",
            f"**Policy Number:** {result.policy_id}  ",
            f"**Generated:** {datetime.now().strftime('%Y-%m-%d %H:%M')}  ",
        ]
        
        # Add source URL if available
        for att in result.attachments:
            if 'source_url' in att:
                lines.append(f"**Source:** [{att['source_url']}]({att['source_url']})")
                break
        
        lines.extend([
            "",
            "---",
            "",
            "## Policy Summary",
            "",
            result.policy_summary or "Policy summary not available.",
        ])
        
        return '\n'.join(lines)
    
    def _generate_code_tables(self, result: DiscoveryResult) -> str:
        """Generate code reference tables section"""
        lines = [
            "---",
            "",
            "## Code Reference Tables",
            "",
        ]
        
        # Collect all unique codes from rules
        inline_codes = set()
        attachment_codes = {}
        
        for rule in result.denial_rules:
            inline_codes.update(rule.codes_inline)
            if rule.codes_from_attachment and rule.attachment_codes:
                att_name = rule.codes_from_attachment
                if att_name not in attachment_codes:
                    attachment_codes[att_name] = {
                        'codes': [],
                        'path': rule.attachment_path,
                    }
                attachment_codes[att_name]['codes'].extend(rule.attachment_codes)
        
        for tactic in result.fraud_tactics:
            inline_codes.update(tactic.codes_inline)
            if tactic.codes_from_attachment and tactic.attachment_codes:
                att_name = tactic.codes_from_attachment
                if att_name not in attachment_codes:
                    attachment_codes[att_name] = {
                        'codes': [],
                        'path': tactic.attachment_path,
                    }
                attachment_codes[att_name]['codes'].extend(tactic.attachment_codes)
        
        # Generate inline codes table
        if inline_codes:
            lines.extend([
                "### Inline Codes (from policy text)",
                "| Code | Type |",
                "|------|------|",
            ])
            for code in sorted(inline_codes):
                code_type = self._get_code_type(code)
                lines.append(f"| {code} | {code_type} |")
            lines.append("")
        
        # Generate attachment code tables
        for att_name, att_info in attachment_codes.items():
            codes = list(set(att_info['codes']))[:20]  # Limit to 20
            if codes:
                lines.extend([
                    f"### {att_name}",
                    f"*Source: [{att_info['path']}]({att_info['path']})*",
                    "",
                    "| Code | Type |",
                    "|------|------|",
                ])
                for code in sorted(codes):
                    code_type = self._get_code_type(code)
                    lines.append(f"| {code} | {code_type} |")
                lines.append("")
        
        return '\n'.join(lines)
    
    def _generate_denial_rules(self, result: DiscoveryResult) -> str:
        """Generate denial rules section, sorted by severity"""
        lines = [
            "---",
            "",
            "## DENIAL RULES",
            "",
        ]
        
        # Categorize rules by severity
        critical_rules = []
        medium_rules = []
        low_rules = []
        
        for rule in result.denial_rules:
            severity = self._get_rule_severity(rule)
            if severity == "CRITICAL":
                critical_rules.append(rule)
            elif severity == "MEDIUM":
                medium_rules.append(rule)
            else:
                low_rules.append(rule)
        
        # Generate CRITICAL rules first
        if critical_rules:
            lines.extend([
                "### CRITICAL SEVERITY - Must Implement",
                "*These rules are explicitly stated as denial triggers in the policy text.*",
                "",
            ])
            for rule in critical_rules:
                lines.append(self._generate_single_rule(rule, "CRITICAL"))
                lines.append("")
        
        # Generate MEDIUM rules
        if medium_rules:
            lines.extend([
                "---",
                "",
                "### MEDIUM SEVERITY - Should Implement",
                "*These rules are derived from policy requirements and definitions.*",
                "",
            ])
            for rule in medium_rules:
                lines.append(self._generate_single_rule(rule, "MEDIUM"))
                lines.append("")
        
        # Generate LOW rules last
        if low_rules:
            lines.extend([
                "---",
                "",
                "### LOW SEVERITY - Nice to Have",
                "*These rules are inferred or provide additional validation.*",
                "",
            ])
            for rule in low_rules:
                lines.append(self._generate_single_rule(rule, "LOW"))
                lines.append("")
        
        return '\n'.join(lines)
    
    def _get_rule_severity(self, rule: DiscoveredRule) -> str:
        """Determine severity level for a denial rule"""
        # CRITICAL: Explicit denial triggers in policy
        critical_keywords = [
            "will not reimburse", "will be denied", "not separately reimbursable",
            "not eligible", "will not be reimbursed"
        ]
        critical_rule_ids = [
            "001", "002", "003", "004", "005", "006", "008", "009", "010"
        ]
        
        # Check rule ID
        for crit_id in critical_rule_ids:
            if rule.rule_id.endswith(crit_id):
                return "CRITICAL"
        
        # Check description for explicit denial language
        desc_lower = rule.description.lower()
        for keyword in critical_keywords:
            if keyword in desc_lower:
                return "CRITICAL"
        
        # MEDIUM: Level of service requirements, staffing
        medium_keywords = ["requirement", "must be", "staffing", "level"]
        for keyword in medium_keywords:
            if keyword in desc_lower:
                return "MEDIUM"
        
        # LOW: Everything else
        return "LOW"
    
    def _generate_single_rule(self, rule: DiscoveredRule, severity: str = "MEDIUM") -> str:
        """Generate markdown for a single denial rule"""
        severity_badge = {
            "CRITICAL": "🔴 CRITICAL",
            "MEDIUM": "🟡 MEDIUM", 
            "LOW": "🟢 LOW"
        }.get(severity, "🟡 MEDIUM")
        
        lines = [
            "---",
            "",
            f"### RULE {rule.rule_id}: {rule.rule_name}",
            f"**Severity:** {severity_badge}",
            "",
            "**1. Denial Code Description:**  ",
            f"`{rule.denial_code}` - {rule.description}",
            "",
            "**2. CPT/HCPCS Codes Required:**",
        ]
        
        # Build codes table
        lines.extend([
            "| Codes | Source |",
            "|-------|--------|",
        ])
        
        if rule.codes_inline:
            codes_str = ', '.join(rule.codes_inline[:10])
            if len(rule.codes_inline) > 10:
                codes_str += '...'
            lines.append(f"| {codes_str} | Inline (policy text) |")
        
        if rule.codes_from_attachment and rule.attachment_path:
            codes_str = ', '.join(rule.attachment_codes[:10]) if rule.attachment_codes else 'See attachment'
            if len(rule.attachment_codes) > 10:
                codes_str += '...'
            lines.append(f"| {codes_str} | [{rule.codes_from_attachment}]({rule.attachment_path}) |")
        
        lines.extend([
            "",
            "**3. Modifiers:**  ",
            rule.modifiers or "N/A",
            "",
            "**4. Other Codes/ICD:**  ",
            rule.other_codes or "N/A",
            "",
            "**5. Denial Conditions:**",
        ])
        
        for condition in rule.denial_conditions:
            lines.append(f"- {condition}")
        
        lines.extend([
            "",
            "**6. Detection Logic:**  ",
            rule.detection_logic or "See denial conditions above.",
            "",
            "**7. Simulated Claims:**",
            "",
        ])
        
        # Build claims table
        if rule.simulated_claims:
            lines.extend([
                "| Claim | DOS | Code | Result |",
                "|-------|-----|------|--------|",
            ])
            for claim in rule.simulated_claims[:5]:
                lines.append(
                    f"| {claim.get('claim', 'CLM-XXX')} | "
                    f"{claim.get('dos', 'YYYY-MM-DD')} | "
                    f"{claim.get('code', 'XXXXX')} | "
                    f"**{claim.get('result', 'UNKNOWN')}** |"
                )
        else:
            lines.append("*No simulated claims available.*")
        
        return '\n'.join(lines)
    
    def _generate_fraud_tactics(self, result: DiscoveryResult) -> str:
        """Generate fraud tactics section, sorted by risk level"""
        lines = [
            "---",
            "",
            "## FRAUD TACTICS / EXPLOITATION PATTERNS",
            "",
        ]
        
        # Categorize tactics by risk level
        high_tactics = []
        medium_tactics = []
        low_tactics = []
        
        for tactic in result.fraud_tactics:
            risk = tactic.risk_level.upper() if tactic.risk_level else "MEDIUM"
            if risk == "HIGH":
                high_tactics.append(tactic)
            elif risk == "MEDIUM":
                medium_tactics.append(tactic)
            else:
                low_tactics.append(tactic)
        
        # Generate HIGH risk tactics first
        if high_tactics:
            lines.extend([
                "### HIGH RISK - Priority Detection",
                "*These tactics have significant financial impact and should be prioritized for detection.*",
                "",
            ])
            for tactic in high_tactics:
                lines.append(self._generate_single_tactic(tactic))
                lines.append("")
        
        # Generate MEDIUM risk tactics
        if medium_tactics:
            lines.extend([
                "---",
                "",
                "### MEDIUM RISK - Standard Detection",
                "*These tactics should be monitored as part of routine fraud detection.*",
                "",
            ])
            for tactic in medium_tactics:
                lines.append(self._generate_single_tactic(tactic))
                lines.append("")
        
        # Generate LOW risk tactics last
        if low_tactics:
            lines.extend([
                "---",
                "",
                "### LOW RISK - Monitoring",
                "*These tactics are less common but should still be monitored.*",
                "",
            ])
            for tactic in low_tactics:
                lines.append(self._generate_single_tactic(tactic))
                lines.append("")
        
        return '\n'.join(lines)
    
    def _generate_single_tactic(self, tactic: DiscoveredTactic) -> str:
        """Generate markdown for a single fraud tactic"""
        risk = tactic.risk_level.upper() if tactic.risk_level else "MEDIUM"
        risk_badge = {
            "HIGH": "🔴 HIGH RISK",
            "MEDIUM": "🟡 MEDIUM RISK",
            "LOW": "🟢 LOW RISK"
        }.get(risk, "🟡 MEDIUM RISK")
        
        lines = [
            "---",
            "",
            f"### TACTIC {tactic.tactic_id}: {tactic.tactic_name}",
            f"**Risk Level:** {risk_badge}",
            "",
            "**1. Description:**  ",
            tactic.description,
            "",
            "**2. CPT Codes Exploited:**",
        ]
        
        # Build codes table
        lines.extend([
            "| Codes | Source |",
            "|-------|--------|",
        ])
        
        if tactic.codes_inline:
            codes_str = ', '.join(tactic.codes_inline[:10])
            if len(tactic.codes_inline) > 10:
                codes_str += '...'
            lines.append(f"| {codes_str} | Inline |")
        
        if tactic.codes_from_attachment and tactic.attachment_path:
            codes_str = ', '.join(tactic.attachment_codes[:10]) if tactic.attachment_codes else 'See attachment'
            lines.append(f"| {codes_str} | [{tactic.codes_from_attachment}]({tactic.attachment_path}) |")
        
        lines.extend([
            "",
            "**3. Modifiers Misused:**  ",
            ', '.join(tactic.modifiers_misused) if tactic.modifiers_misused else "N/A",
            "",
            "**4. Other Codes:**  ",
            "N/A",
            "",
            "**5. Exploitation Logic:**  ",
            tactic.exploitation_logic or "See description above.",
            "",
            "**6. Example Fraud Claim:**",
            "",
        ])
        
        # Build example claims table
        if tactic.example_claims:
            lines.extend([
                "| Claim | Code | Justification | Actual Intent |",
                "|-------|------|---------------|---------------|",
            ])
            for claim in tactic.example_claims[:3]:
                lines.append(
                    f"| {claim.get('claim', 'CLM-F1')} | "
                    f"{claim.get('code', 'XXXXX')} | "
                    f"{claim.get('justification', 'N/A')} | "
                    f"{claim.get('actual_intent', 'N/A')} |"
                )
        else:
            lines.append("*No example claims available.*")
        
        return '\n'.join(lines)
    
    def _generate_summary_tables(self, result: DiscoveryResult) -> str:
        """Generate summary tables sorted by severity/risk"""
        lines = [
            "---",
            "",
            "## Summary Tables",
            "",
            "### Denial Rules Summary (Sorted by Severity)",
            "| Severity | Rule ID | Denial Code | Description | Key Condition |",
            "|----------|---------|-------------|-------------|---------------|",
        ]
        
        # Sort rules by severity
        sorted_rules = sorted(result.denial_rules, key=lambda r: (
            0 if self._get_rule_severity(r) == "CRITICAL" else
            1 if self._get_rule_severity(r) == "MEDIUM" else 2
        ))
        
        for rule in sorted_rules:
            severity = self._get_rule_severity(rule)
            severity_icon = {"CRITICAL": "🔴", "MEDIUM": "🟡", "LOW": "🟢"}.get(severity, "🟡")
            condition = rule.denial_conditions[0] if rule.denial_conditions else "N/A"
            desc = rule.rule_name[:35] + "..." if len(rule.rule_name) > 35 else rule.rule_name
            lines.append(f"| {severity_icon} {severity} | {rule.rule_id} | {rule.denial_code} | {desc} | {condition} |")
        
        lines.extend([
            "",
            "### Fraud Tactics Summary (Sorted by Risk)",
            "| Risk | Tactic ID | Tactic Name |",
            "|------|-----------|-------------|",
        ])
        
        # Sort tactics by risk
        sorted_tactics = sorted(result.fraud_tactics, key=lambda t: (
            0 if t.risk_level.upper() == "HIGH" else
            1 if t.risk_level.upper() == "MEDIUM" else 2
        ))
        
        for tactic in sorted_tactics:
            risk = tactic.risk_level.upper() if tactic.risk_level else "MEDIUM"
            risk_icon = {"HIGH": "🔴", "MEDIUM": "🟡", "LOW": "🟢"}.get(risk, "🟡")
            name = tactic.tactic_name[:45] + "..." if len(tactic.tactic_name) > 45 else tactic.tactic_name
            lines.append(f"| {risk_icon} {risk} | {tactic.tactic_id} | {name} |")
        
        return '\n'.join(lines)
    
    def _generate_footer(self, result: DiscoveryResult) -> str:
        """Generate footer with references"""
        lines = [
            "---",
            "",
            "## Attachments",
            "",
        ]
        
        for att in result.attachments:
            lines.append(f"- [{att.get('attachment_name', 'Attachment')}]({att.get('file_path', '#')}) - {att.get('attachment_description', 'N/A')}")
        
        lines.extend([
            "",
            "---",
            "",
            f"*Generated by Pattern Discovery Agent on {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}*",
        ])
        
        return '\n'.join(lines)
    
    def _get_code_type(self, code: str) -> str:
        """Determine code type from code value"""
        if not code:
            return "Unknown"
        
        code = str(code).strip()
        
        # HCPCS: Letter + 4 digits
        if len(code) == 5 and code[0].isalpha() and code[1:].isdigit():
            return "HCPCS"
        
        # CPT: 5 digits
        if len(code) == 5 and code.isdigit():
            return "CPT"
        
        # PLA: 4 digits + U
        if len(code) == 5 and code[:4].isdigit() and code[4] == 'U':
            return "PLA"
        
        # Modifier: 2 characters
        if len(code) == 2:
            return "Modifier"
        
        return "Code"


# =============================================================================
# CLI Usage
# =============================================================================

if __name__ == "__main__":
    # Test with sample data
    from processors.pattern_discovery import DiscoveryResult, DiscoveredRule, DiscoveredTactic
    
    result = DiscoveryResult(
        policy_id="TEST-001",
        policy_name="Test Policy",
        policy_summary="This is a test policy for demonstration.",
        rule_prefix="TST",
        denial_rules=[
            DiscoveredRule(
                rule_id="TST-001",
                rule_name="Test Denial Rule",
                denial_code="TST-DEN",
                description="Test denial rule description",
                codes_inline=["80305", "80306"],
                denial_conditions=["SAME_DAY", "SAME_PATIENT"],
                detection_logic="IF count > 1 THEN DENY",
            )
        ],
        fraud_tactics=[
            DiscoveredTactic(
                tactic_id="TST-FT001",
                tactic_name="Test Fraud Tactic",
                description="Test fraud tactic description",
                codes_inline=["80307"],
                risk_level="HIGH",
            )
        ],
    )
    
    generator = MarkdownGenerator()
    markdown = generator.generate(result)
    print(markdown[:2000])
