"""
JSON Tool - Reads and writes extraction data as JSON files

Provides methods to:
- Save extraction output to JSON
- Load extraction output from JSON
- Save validation reports
"""
import json
from pathlib import Path
from typing import Optional, Dict, Any
from datetime import datetime

import sys
sys.path.append(str(Path(__file__).parent.parent))

from config import OUTPUT_DIR
from schemas.ontology_models import ExtractionOutput, ValidationReport


class JsonTool:
    """
    Tool for reading/writing JSON extraction data.
    """
    
    def __init__(self, output_dir: Path = OUTPUT_DIR):
        """Initialize with output directory"""
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)
    
    def save_extraction(
        self,
        extraction: ExtractionOutput,
        filename: str = "extracted_policy.json",
    ) -> Path:
        """
        Save extraction output to JSON file.
        
        Args:
            extraction: Complete extraction output
            filename: Output filename
            
        Returns:
            Path to saved file
        """
        output_path = self.output_dir / filename
        
        # Convert to dict with proper serialization
        data = extraction.model_dump(mode="json")
        
        # Add metadata
        data["_metadata"] = {
            "extracted_at": datetime.now().isoformat(),
            "total_nodes": extraction.total_nodes(),
            "denial_rules_count": len(extraction.denial_rules),
            "tactics_count": len(extraction.tactics),
            "cpt_codes_count": len(extraction.cpt_codes),
            "hcpcs_codes_count": len(extraction.hcpcs_codes),
            "modifiers_count": len(extraction.modifiers),
            "attachments_count": len(extraction.attachments),
            "relationships_count": len(extraction.relationships),
        }
        
        with open(output_path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False, default=str)
        
        print(f"[OK] Saved extraction to: {output_path}")
        return output_path
    
    def load_extraction(
        self,
        filename: str = "extracted_policy.json",
    ) -> Optional[ExtractionOutput]:
        """
        Load extraction output from JSON file.
        
        Args:
            filename: Input filename
            
        Returns:
            ExtractionOutput or None if file doesn't exist
        """
        input_path = self.output_dir / filename
        
        if not input_path.exists():
            print(f"[ERROR] File not found: {input_path}")
            return None
        
        with open(input_path, "r", encoding="utf-8") as f:
            data = json.load(f)
        
        # Remove metadata before parsing
        data.pop("_metadata", None)
        
        return ExtractionOutput(**data)
    
    def save_validation_report(
        self,
        report: ValidationReport,
        filename: str = "validation_report.json",
    ) -> Path:
        """
        Save validation report to JSON file.
        
        Args:
            report: Validation report
            filename: Output filename
            
        Returns:
            Path to saved file
        """
        output_path = self.output_dir / filename
        
        data = report.model_dump(mode="json")
        
        with open(output_path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False, default=str)
        
        print(f"[OK] Saved validation report to: {output_path}")
        return output_path
    
    def save_raw_json(
        self,
        data: Dict[str, Any],
        filename: str,
    ) -> Path:
        """
        Save raw dictionary to JSON file.
        
        Args:
            data: Dictionary to save
            filename: Output filename
            
        Returns:
            Path to saved file
        """
        output_path = self.output_dir / filename
        
        with open(output_path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False, default=str)
        
        return output_path
    
    def load_raw_json(
        self,
        filename: str,
    ) -> Optional[Dict[str, Any]]:
        """
        Load raw JSON file as dictionary.
        
        Args:
            filename: Input filename
            
        Returns:
            Dictionary or None if file doesn't exist
        """
        input_path = self.output_dir / filename
        
        if not input_path.exists():
            return None
        
        with open(input_path, "r", encoding="utf-8") as f:
            return json.load(f)


# =============================================================================
# CLI Usage
# =============================================================================

if __name__ == "__main__":
    tool = JsonTool()
    print(f"Output directory: {tool.output_dir}")
