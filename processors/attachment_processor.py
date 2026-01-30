"""
Attachment Processor - Handles Excel/CSV policy attachments

Reads attachment files, extracts headers and sample rows,
uses LLM to generate meaningful metadata for pattern analysis.
"""
import pandas as pd
import json
import shutil
from pathlib import Path
from typing import Optional, Dict, Any, List
from datetime import datetime

from langchain_anthropic import ChatAnthropic
from langchain_core.messages import HumanMessage, SystemMessage

import sys
sys.path.append(str(Path(__file__).parent.parent))

from config import (
    ANTHROPIC_API_KEY,
    CLAUDE_MODEL,
    ATTACHMENTS_DIR,
    ATTACHMENT_SAMPLE_ROWS,
)
from schemas.ontology_models import (
    Attachment,
    ColumnDefinition,
    AttachmentDataType,
)


class AttachmentProcessor:
    """
    Processes Excel/CSV attachments for policy extraction.
    
    Workflow:
    1. Read file (Excel or CSV)
    2. Extract headers and first N rows
    3. Use LLM to generate meaningful metadata
    4. Save file to kg/attachments/{policy_id}/
    5. Save metadata JSON alongside file
    """
    
    def __init__(self, llm: Optional[ChatAnthropic] = None):
        """Initialize with optional LLM (will create if not provided)"""
        self.llm = llm or ChatAnthropic(
            model=CLAUDE_MODEL,
            api_key=ANTHROPIC_API_KEY,
            max_tokens=2048,
            temperature=0.0,
        )
        
    def process(
        self,
        file_path: str,
        policy_id: str,
        attachment_seq: int = 1,
    ) -> Attachment:
        """
        Process an attachment file and generate metadata.
        
        Args:
            file_path: Path to Excel/CSV file
            policy_id: Parent policy ID
            attachment_seq: Sequence number for this attachment
            
        Returns:
            Attachment model with all metadata populated
        """
        file_path = Path(file_path)
        
        if not file_path.exists():
            raise FileNotFoundError(f"Attachment file not found: {file_path}")
            
        # Read file based on extension
        df = self._read_file(file_path)
        
        # Extract sample data
        headers = df.columns.tolist()
        first_rows = df.head(ATTACHMENT_SAMPLE_ROWS).to_dict('records')
        row_count = len(df)
        
        # Generate metadata using LLM
        metadata = self._generate_metadata(
            original_filename=file_path.name,
            headers=headers,
            sample_rows=first_rows[:3],  # Send only 3 rows to LLM
            row_count=row_count,
            policy_id=policy_id,
        )
        
        # Create attachment ID
        attachment_id = f"ATT-{policy_id}-{attachment_seq:03d}"
        
        # Create output directory
        output_dir = ATTACHMENTS_DIR / policy_id
        output_dir.mkdir(parents=True, exist_ok=True)
        
        # Generate safe filename
        safe_name = self._sanitize_filename(metadata["attachment_name"])
        output_filename = f"{safe_name}{file_path.suffix}"
        output_path = output_dir / output_filename
        
        # Copy file to attachments directory
        shutil.copy2(file_path, output_path)
        
        # Build column definitions
        columns = []
        for col_data in metadata.get("columns", []):
            columns.append(ColumnDefinition(
                name=col_data.get("name", ""),
                description=col_data.get("description", ""),
                sample=col_data.get("sample", ""),
            ))
        
        # Create Attachment model
        attachment = Attachment(
            attachment_id=attachment_id,
            policy_id=policy_id,
            original_filename=file_path.name,
            attachment_name=metadata["attachment_name"],
            attachment_description=metadata["attachment_description"],
            file_path=str(output_path.relative_to(Path(__file__).parent.parent)),
            data_type=AttachmentDataType(metadata.get("data_type", "other")),
            columns=columns,
            row_count=row_count,
            headers_sample=headers,
            first_3_rows=first_rows,
            created_at=datetime.now(),
        )
        
        # Save metadata JSON
        metadata_path = output_dir / f"{safe_name}_metadata.json"
        with open(metadata_path, "w", encoding="utf-8") as f:
            json.dump(attachment.model_dump(mode="json"), f, indent=2, default=str)
            
        print(f"[OK] Processed attachment: {attachment.attachment_name}")
        print(f"  - Saved to: {output_path}")
        print(f"  - Metadata: {metadata_path}")
        
        return attachment
    
    def _read_file(self, file_path: Path) -> pd.DataFrame:
        """Read Excel or CSV file into DataFrame"""
        suffix = file_path.suffix.lower()
        
        if suffix in [".xlsx", ".xls"]:
            try:
                return pd.read_excel(file_path, engine="openpyxl")
            except Exception:
                # Fallback for mislabeled Excel files (e.g., HTML saved as .xlsx)
                try:
                    tables = pd.read_html(file_path)
                    if tables:
                        return tables[0]
                except Exception:
                    pass
                raise
        elif suffix == ".csv":
            return pd.read_csv(file_path)
        else:
            raise ValueError(f"Unsupported file type: {suffix}")
    
    def _generate_metadata(
        self,
        original_filename: str,
        headers: List[str],
        sample_rows: List[Dict[str, Any]],
        row_count: int,
        policy_id: str,
    ) -> Dict[str, Any]:
        """Use LLM to generate meaningful metadata for the attachment"""
        
        system_prompt = """You are a healthcare policy analyst. Analyze the attachment file and generate metadata.

You must respond with ONLY a valid JSON object (no markdown, no explanation) with this exact structure:
{
    "attachment_name": "A clear, descriptive name for this attachment",
    "attachment_description": "A detailed description of what this attachment contains and its purpose",
    "data_type": "one of: code_list, modifier_list, bundled_codes, reference_table, fee_schedule, other",
    "columns": [
        {"name": "column_name", "description": "what this column contains", "sample": "sample_value"}
    ]
}

Data type guidelines:
- code_list: Contains CPT, HCPCS, or other medical codes
- modifier_list: Contains procedure modifiers (e.g., origin/destination modifiers)
- bundled_codes: Contains codes that are bundled/included in another service
- reference_table: General reference information
- fee_schedule: Payment/fee information
- other: Anything else"""

        user_prompt = f"""Analyze this policy attachment and generate metadata:

Original Filename: {original_filename}
Policy ID: {policy_id}
Total Rows: {row_count}

Column Headers:
{json.dumps(headers, indent=2)}

Sample Data (first 3 rows):
{json.dumps(sample_rows, indent=2)}

Generate the metadata JSON:"""

        try:
            response = self.llm.invoke([
                SystemMessage(content=system_prompt),
                HumanMessage(content=user_prompt),
            ])
            
            # Parse JSON response
            content = response.content.strip()
            # Remove markdown code blocks if present
            if content.startswith("```"):
                content = content.split("```")[1]
                if content.startswith("json"):
                    content = content[4:]
            content = content.strip()
            
            metadata = json.loads(content)
            return metadata
            
        except json.JSONDecodeError as e:
            print(f"Warning: Could not parse LLM response as JSON: {e}")
            # Return default metadata
            return {
                "attachment_name": original_filename.replace("_", " ").replace("-", " ").title(),
                "attachment_description": f"Attachment from policy {policy_id}",
                "data_type": "other",
                "columns": [{"name": h, "description": h, "sample": ""} for h in headers],
            }
        except Exception as e:
            print(f"Warning: Error generating metadata: {e}")
            return {
                "attachment_name": original_filename,
                "attachment_description": f"Attachment from policy {policy_id}",
                "data_type": "other",
                "columns": [{"name": h, "description": h, "sample": ""} for h in headers],
            }
    
    def _sanitize_filename(self, name: str) -> str:
        """Convert attachment name to safe filename"""
        # Replace spaces and special chars
        safe = name.lower()
        safe = safe.replace(" ", "_")
        safe = "".join(c for c in safe if c.isalnum() or c in "_-")
        # Limit length
        return safe[:50]


# =============================================================================
# CLI Usage
# =============================================================================

if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description="Process policy attachments")
    parser.add_argument("file", help="Path to Excel/CSV attachment")
    parser.add_argument("--policy-id", required=True, help="Policy ID")
    parser.add_argument("--seq", type=int, default=1, help="Attachment sequence number")
    
    args = parser.parse_args()
    
    processor = AttachmentProcessor()
    attachment = processor.process(
        file_path=args.file,
        policy_id=args.policy_id,
        attachment_seq=args.seq,
    )
    
    print("\nAttachment Metadata:")
    print(json.dumps(attachment.model_dump(mode="json"), indent=2, default=str))
