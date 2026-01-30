"""
Code Validator - cross-check CPT/HCPCS codes against source documents.

Uses raw policy text and attachment files to confirm that extracted codes
actually appear in the source. Flags any codes that look hallucinated.
"""

import re
from pathlib import Path
from typing import Dict, List, Set, Tuple

import pandas as pd


class CodeValidator:
    """Validate extracted CPT/HCPCS codes against source text and attachments."""

    CODE_PATTERN = re.compile(r"\b[A-Z]?\d{4,5}[A-Z]?\b")

    def extract_codes_from_text(self, text: str) -> Set[str]:
        """Extract potential CPT/HCPCS codes from free text."""
        codes = set(self.CODE_PATTERN.findall(text or ""))
        return codes

    def extract_codes_from_attachment_file(self, attachment_path: Path) -> Set[str]:
        """Extract codes from an attachment file (Excel/CSV)."""
        codes: Set[str] = set()
        if not attachment_path.exists():
            return codes

        suffix = attachment_path.suffix.lower()
        try:
            if suffix in [".xlsx", ".xls"]:
                df = pd.read_excel(attachment_path)
            elif suffix == ".csv":
                df = pd.read_csv(attachment_path)
            else:
                return codes
        except Exception:
            return codes

        # Try all columns for code-like values
        for col in df.columns:
            series = df[col].dropna()
            for val in series.astype(str):
                match = self.CODE_PATTERN.fullmatch(val.strip())
                if match:
                    codes.add(match.group(0))
        return codes

    def gather_source_codes(
        self,
        raw_policy_text: str,
        attachment_metadata: List[Dict],
        base_dir: Path,
    ) -> Set[str]:
        """Collect all codes from raw text and attachment files."""
        source_codes = set()
        source_codes |= self.extract_codes_from_text(raw_policy_text)

        for meta in attachment_metadata or []:
            file_path = meta.get("file_path")
            if not file_path:
                continue
            att_path = (base_dir / file_path).resolve()
            source_codes |= self.extract_codes_from_attachment_file(att_path)

        return source_codes

    def validate_extracted_codes(
        self,
        extracted_json: Dict,
        source_codes: Set[str],
    ) -> Dict:
        """
        Compare extracted CPT/HCPCS codes with source codes.

        Flags codes missing from source as potential hallucinations.
        """
        invalid_codes: List[Tuple[str, str]] = []  # (code, entity_type)
        checked_codes: Set[str] = set()

        # Check CPT codes block
        for code_entry in extracted_json.get("cpt_codes", []):
            code = str(code_entry.get("code", "")).strip()
            if not code:
                continue
            checked_codes.add(code)
            if code not in source_codes:
                invalid_codes.append((code, "cpt_code"))

        # Check HCPCS codes block
        for code_entry in extracted_json.get("hcpcs_codes", []):
            code = str(code_entry.get("code", "")).strip()
            if not code:
                continue
            checked_codes.add(code)
            if code not in source_codes:
                invalid_codes.append((code, "hcpcs_code"))

        return {
            "checked_codes": sorted(checked_codes),
            "invalid_codes": [{"code": c, "entity_type": et} for c, et in invalid_codes],
            "is_codes_valid": len(invalid_codes) == 0,
            "source_code_count": len(source_codes),
            "checked_code_count": len(checked_codes),
        }

