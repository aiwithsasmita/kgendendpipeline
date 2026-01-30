"""
Policy Parser - Extracts sections and code references from raw policy text

Parses raw policy PDF text into logical sections and extracts:
- Inline CPT/HCPCS/modifier codes
- Attachment references (e.g., "See Bundled Codes list")
- Policy metadata (ID, name, dates)
"""
import re
from typing import Dict, List, Optional, Tuple
from dataclasses import dataclass, field


@dataclass
class CodeReference:
    """A code or code range found in text"""
    code: str
    code_type: str  # CPT, HCPCS, Modifier, PLA
    context: str  # Surrounding text
    line_number: int


@dataclass
class AttachmentReference:
    """A reference to an attachment in the policy text"""
    reference_text: str  # e.g., "Ambulance Bundled Codes list"
    context: str  # Surrounding sentence
    line_number: int


@dataclass
class PolicySection:
    """A logical section of the policy document"""
    name: str
    content: str
    start_line: int
    end_line: int
    codes: List[CodeReference] = field(default_factory=list)
    attachment_refs: List[AttachmentReference] = field(default_factory=list)


@dataclass
class ParsedPolicy:
    """Complete parsed policy document"""
    policy_id: Optional[str] = None
    policy_name: Optional[str] = None
    source_url: Optional[str] = None
    sections: List[PolicySection] = field(default_factory=list)
    all_codes: List[CodeReference] = field(default_factory=list)
    all_attachment_refs: List[AttachmentReference] = field(default_factory=list)
    raw_text: str = ""


class PolicyParser:
    """
    Parses raw policy text into structured sections and extracts code references.
    """
    
    # Common section headers in UHC policies
    SECTION_PATTERNS = [
        r"^#+\s*(.+)$",  # Markdown headers
        r"^([A-Z][A-Za-z\s]+)$",  # Title case lines
        r"^(Application|Policy|Overview|Reimbursement|Guidelines|Definitions|Questions|Attachments|Resources|History)\s*$",
    ]
    
    # Code patterns
    CPT_PATTERN = r"\b(\d{5})\b"  # 5-digit CPT codes
    HCPCS_PATTERN = r"\b([A-Z]\d{4})\b"  # Letter + 4 digits (A0427, G0480)
    PLA_PATTERN = r"\b(\d{4}U)\b"  # PLA codes like 0007U
    MODIFIER_PATTERN = r"\b([A-Z]{2}|\d{2})\b"  # Two-letter or two-digit modifiers
    CODE_RANGE_PATTERN = r"\b(\d{5})\s*[-–]\s*(\d{5})\b"  # Code ranges like 80320-80377
    HCPCS_RANGE_PATTERN = r"\b([A-Z]\d{4})\s*[-–]\s*([A-Z]\d{4})\b"  # A0225-A0999
    
    # Attachment reference patterns
    ATTACHMENT_PATTERNS = [
        r"[Ss]ee\s+(?:the\s+)?([A-Za-z\s]+(?:list|codes|attachment|table))",
        r"(?:on|in)\s+the\s+([A-Za-z\s]+(?:list|codes|attachment|table))",
        r"(?:refer\s+to|per)\s+(?:the\s+)?([A-Za-z\s]+(?:list|codes|attachment))",
        r"\[([A-Za-z\s]+)\]\s*attachment",
        r"Attachment\s*[:#]?\s*([A-Za-z0-9\s]+)",
    ]
    
    def __init__(self):
        pass
    
    def parse(self, raw_text: str) -> ParsedPolicy:
        """
        Parse raw policy text into structured format.
        
        Args:
            raw_text: Raw policy text
            
        Returns:
            ParsedPolicy with sections, codes, and attachment references
        """
        result = ParsedPolicy(raw_text=raw_text)
        
        # Extract metadata
        result.policy_id = self._extract_policy_id(raw_text)
        result.policy_name = self._extract_policy_name(raw_text)
        result.source_url = self._extract_source_url(raw_text)
        
        # Split into sections
        result.sections = self._split_into_sections(raw_text)
        
        # Extract codes and attachment references from each section
        for section in result.sections:
            section.codes = self._extract_codes(section.content, section.start_line)
            section.attachment_refs = self._extract_attachment_refs(section.content, section.start_line)
            result.all_codes.extend(section.codes)
            result.all_attachment_refs.extend(section.attachment_refs)
        
        # Deduplicate codes
        result.all_codes = self._deduplicate_codes(result.all_codes)
        
        return result
    
    def _extract_policy_id(self, text: str) -> Optional[str]:
        """Extract policy ID from text"""
        patterns = [
            r"Policy\s*(?:Number|#|No\.?)[\s:]+([A-Z0-9]+)",
            r"(\d{4}R\d{4}[A-Z]?)",  # Pattern like 2026R0123A
        ]
        for pattern in patterns:
            match = re.search(pattern, text, re.IGNORECASE)
            if match:
                return match.group(1)
        return None
    
    def _extract_policy_name(self, text: str) -> Optional[str]:
        """Extract policy name from text"""
        # Look for title patterns
        patterns = [
            r"^#\s*(.+Policy.+)$",
            r"^(.+Policy),?\s*Professional",
            r"^(.+Reimbursement Policy)",
        ]
        for pattern in patterns:
            match = re.search(pattern, text, re.MULTILINE | re.IGNORECASE)
            if match:
                return match.group(1).strip()
        
        # Fallback: first non-empty line
        lines = text.strip().split('\n')
        for line in lines[:10]:
            line = line.strip()
            if line and len(line) > 10:
                return line
        return None
    
    def _extract_source_url(self, text: str) -> Optional[str]:
        """Extract source URL from text"""
        match = re.search(r"(https?://[^\s\)]+\.pdf)", text)
        if match:
            return match.group(1)
        return None
    
    def _split_into_sections(self, text: str) -> List[PolicySection]:
        """Split text into logical sections"""
        sections = []
        lines = text.split('\n')
        
        current_section = None
        current_content = []
        current_start = 0
        
        for i, line in enumerate(lines):
            # Check if this line is a section header
            is_header = False
            header_name = None
            
            # Check markdown headers
            md_match = re.match(r"^#+\s*(.+)$", line)
            if md_match:
                is_header = True
                header_name = md_match.group(1).strip()
            
            # Check title case headers
            elif line.strip() and line.strip()[0].isupper():
                words = line.strip().split()
                if len(words) <= 5 and all(w[0].isupper() or w.lower() in ['and', 'or', 'the', 'of', 'for', 'to'] for w in words if w):
                    # Check if it's a known section
                    known_sections = ['Application', 'Policy', 'Overview', 'Reimbursement', 'Guidelines', 
                                     'Definitions', 'Questions', 'Attachments', 'Resources', 'History',
                                     'Table of Contents', 'Summary']
                    if any(known in line for known in known_sections):
                        is_header = True
                        header_name = line.strip()
            
            if is_header and header_name:
                # Save previous section
                if current_section:
                    sections.append(PolicySection(
                        name=current_section,
                        content='\n'.join(current_content),
                        start_line=current_start,
                        end_line=i - 1,
                    ))
                
                current_section = header_name
                current_content = []
                current_start = i
            else:
                current_content.append(line)
        
        # Save last section
        if current_section:
            sections.append(PolicySection(
                name=current_section,
                content='\n'.join(current_content),
                start_line=current_start,
                end_line=len(lines) - 1,
            ))
        
        # If no sections found, create one "Main" section
        if not sections:
            sections.append(PolicySection(
                name="Main",
                content=text,
                start_line=0,
                end_line=len(lines) - 1,
            ))
        
        return sections
    
    def _extract_codes(self, text: str, base_line: int = 0) -> List[CodeReference]:
        """Extract all code references from text"""
        codes = []
        lines = text.split('\n')
        
        for i, line in enumerate(lines):
            line_num = base_line + i
            
            # Extract HCPCS codes (letter + 4 digits)
            for match in re.finditer(self.HCPCS_PATTERN, line):
                code = match.group(1)
                # Filter out common false positives
                if not self._is_false_positive(code, line):
                    codes.append(CodeReference(
                        code=code,
                        code_type="HCPCS",
                        context=line.strip(),
                        line_number=line_num,
                    ))
            
            # Extract CPT codes (5 digits)
            for match in re.finditer(self.CPT_PATTERN, line):
                code = match.group(1)
                # Filter out years and other numbers
                if not self._is_year_or_number(code, line):
                    codes.append(CodeReference(
                        code=code,
                        code_type="CPT",
                        context=line.strip(),
                        line_number=line_num,
                    ))
            
            # Extract PLA codes
            for match in re.finditer(self.PLA_PATTERN, line):
                codes.append(CodeReference(
                    code=match.group(1),
                    code_type="PLA",
                    context=line.strip(),
                    line_number=line_num,
                ))
        
        return codes
    
    def _is_false_positive(self, code: str, context: str) -> bool:
        """Check if a code is likely a false positive"""
        # Common false positives
        false_positives = ['R0123', 'R6005']  # Policy IDs
        if code in false_positives:
            return True
        
        # Check if it's part of a policy number
        if re.search(rf"\d{{4}}{code}", context):
            return True
        
        return False
    
    def _is_year_or_number(self, code: str, context: str) -> bool:
        """Check if a 5-digit code is actually a year or other number"""
        # Years 2020-2030
        if code.startswith('202') or code.startswith('203'):
            if 'copyright' in context.lower() or 'date' in context.lower():
                return True
        
        # Check surrounding context for date patterns
        if re.search(rf"{code[:4]}[-/]", context):
            return True
        
        return False
    
    def _extract_attachment_refs(self, text: str, base_line: int = 0) -> List[AttachmentReference]:
        """Extract attachment references from text"""
        refs = []
        lines = text.split('\n')
        
        for i, line in enumerate(lines):
            line_num = base_line + i
            
            for pattern in self.ATTACHMENT_PATTERNS:
                for match in re.finditer(pattern, line, re.IGNORECASE):
                    ref_text = match.group(1).strip()
                    # Clean up the reference text
                    ref_text = re.sub(r'\s+', ' ', ref_text)
                    if len(ref_text) > 3:  # Filter out very short matches
                        refs.append(AttachmentReference(
                            reference_text=ref_text,
                            context=line.strip(),
                            line_number=line_num,
                        ))
        
        return refs
    
    def _deduplicate_codes(self, codes: List[CodeReference]) -> List[CodeReference]:
        """Remove duplicate codes, keeping first occurrence"""
        seen = set()
        unique = []
        for code in codes:
            if code.code not in seen:
                seen.add(code.code)
                unique.append(code)
        return unique
    
    def get_code_summary(self, parsed: ParsedPolicy) -> Dict[str, List[str]]:
        """Get summary of codes by type"""
        summary = {
            "CPT": [],
            "HCPCS": [],
            "PLA": [],
            "Modifier": [],
        }
        for code in parsed.all_codes:
            if code.code_type in summary:
                summary[code.code_type].append(code.code)
        return summary


# =============================================================================
# CLI Usage
# =============================================================================

if __name__ == "__main__":
    import sys
    
    if len(sys.argv) < 2:
        print("Usage: python policy_parser.py <policy_text_file>")
        sys.exit(1)
    
    with open(sys.argv[1], "r", encoding="utf-8") as f:
        text = f.read()
    
    parser = PolicyParser()
    result = parser.parse(text)
    
    print(f"Policy ID: {result.policy_id}")
    print(f"Policy Name: {result.policy_name}")
    print(f"Source URL: {result.source_url}")
    print(f"\nSections ({len(result.sections)}):")
    for section in result.sections:
        print(f"  - {section.name} (lines {section.start_line}-{section.end_line})")
    
    print(f"\nCodes Found ({len(result.all_codes)}):")
    summary = parser.get_code_summary(result)
    for code_type, codes in summary.items():
        if codes:
            print(f"  {code_type}: {', '.join(codes[:10])}{'...' if len(codes) > 10 else ''}")
    
    print(f"\nAttachment References ({len(result.all_attachment_refs)}):")
    for ref in result.all_attachment_refs:
        print(f"  - '{ref.reference_text}'")
