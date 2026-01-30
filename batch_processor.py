"""
Batch Processor - Process multiple UHC policies end-to-end

Pipeline for each policy:
1. Raw text (already extracted)
2. Download attachments from PDF links
3. Run AttachmentProcessor to generate metadata
4. Run PatternDiscovery to generate denial rules/tactics
5. Run extraction workflow to convert to JSON
6. Load into Neo4j using ontology
7. Validate and report

Usage:
    python batch_processor.py --all              # Process all 9 policies
    python batch_processor.py --policy Acupuncture  # Process single policy
"""
import argparse
import json
import os
import re
import sys
import requests
import time
from pathlib import Path
from datetime import datetime
from typing import Dict, List, Any, Optional

# Add parent to path for imports
sys.path.insert(0, str(Path(__file__).parent))

from config import OUTPUT_DIR, KG_DIR, ATTACHMENTS_DIR
from processors.pattern_discovery import PatternDiscovery
from processors.attachment_processor import AttachmentProcessor
from graph.workflow import run_extraction


# =============================================================================
# Policy Definitions - All 9 UHC Policies
# =============================================================================

POLICIES = {
    "Acupuncture": {
        "policy_id": "2025R6006A",
        "raw_text_file": "UHC_Acupuncture_Policy_Raw.txt",
        "pdf_url": "https://www.uhcprovider.com/content/dam/provider/docs/public/policies/comm-reimbursement/COMM-Acupuncture-Policy.pdf",
        "attachment_urls": [],  # No attachments in this policy
    },
    "Add_On_Codes": {
        "policy_id": "2026R0071A",
        "raw_text_file": "UHC_Add_On_Codes_Policy_Raw.txt",
        "pdf_url": "https://www.uhcprovider.com/content/dam/provider/docs/public/policies/comm-reimbursement/COMM-Add-On-Codes-Policy.pdf",
        "attachment_urls": [
            # Add-on to Primary Code Relationship List - typically Excel/PDF
            "https://www.uhcprovider.com/content/dam/provider/docs/public/policies/attachments/comm-reimbursement/Add-on-to-Primary-Code-Relationship-List.xlsx"
        ],
    },
    "Advanced_Practice_Providers": {
        "policy_id": "2025R5009A",
        "raw_text_file": "UHC_Advanced_Practice_Providers_Policy_Raw.txt",
        "pdf_url": "https://www.uhcprovider.com/content/dam/provider/docs/public/policies/comm-reimbursement/COMM-Advanced-Practice-Providers-EM-Procedures-Policy.pdf",
        "attachment_urls": [],  # No attachments
    },
    "After_Hours_Weekend_Care": {
        "policy_id": "2025R0044A",
        "raw_text_file": "UHC_After_Hours_Weekend_Care_Policy_Raw.txt",
        "pdf_url": "https://www.uhcprovider.com/content/dam/provider/docs/public/policies/comm-reimbursement/COMM-After-Hours-Weekend-Care-Policy.pdf",
        "attachment_urls": [],  # No attachments
    },
    "Age_Based_Codes": {
        "policy_id": "2025R5032A",
        "raw_text_file": "UHC_Age_Based_Codes_Policy_Raw.txt",
        "pdf_url": "https://www.uhcprovider.com/content/dam/provider/docs/public/policies/comm-reimbursement/COMM-Age-Based-Codes-Policy-Professional.pdf",
        "attachment_urls": [
            "https://www.uhcprovider.com/content/dam/provider/docs/public/policies/attachments/comm-reimbursement/Age-Based-Proc-Codes-Policy-List.xlsx"
        ],
    },
    "Assistant_Surgery": {
        "policy_id": "2026R5000A",
        "raw_text_file": "UHC_Assistant_Surgery_Policy_Raw.txt",
        "pdf_url": "https://www.uhcprovider.com/content/dam/provider/docs/public/policies/exchange-reimbursement/VB-Exchange-Assistant-at-Surgery-Services-Policy-Professional.pdf",
        "attachment_urls": [
            "https://www.uhcprovider.com/content/dam/provider/docs/public/policies/attachments/exchange-reimbursement/VB-Assistant-at-Surgery-Policy-List.xlsx"
        ],
    },
    "B_Bundle_Codes": {
        "policy_id": "2026R0100B",
        "raw_text_file": "UHC_B_Bundle_Codes_Policy_Raw.txt",
        "pdf_url": "https://www.uhcprovider.com/content/dam/provider/docs/public/policies/comm-reimbursement/COMM-B-Bundle-Codes-Policy.pdf",
        "attachment_urls": [],  # Codes are inline in the policy
    },
    "Bilateral_Procedures": {
        "policy_id": "2026R0023A",
        "raw_text_file": "UHC_Bilateral_Procedures_Policy_Raw.txt",
        "pdf_url": "https://www.uhcprovider.com/content/dam/provider/docs/public/policies/comm-reimbursement/COMM-Bilateral-Procedures-Policy.pdf",
        "attachment_urls": [
            "https://www.uhcprovider.com/content/dam/provider/docs/public/policies/attachments/comm-reimbursement/Bilateral-Eligible-Procedures-Policy-List.xlsx"
        ],
    },
    "CLIA_ID_Requirements": {
        "policy_id": "2026R6000A",
        "raw_text_file": "UHC_CLIA_ID_Requirements_Policy_Raw.txt",
        "pdf_url": "https://www.uhcprovider.com/content/dam/provider/docs/public/policies/comm-reimbursement/COMM-CLIA-ID-Requirements-Policy.pdf",
        "attachment_urls": [],  # Links to CMS website
    },
    "Global_Days": {
        "policy_id": "2026R0005A",
        "raw_text_file": "UHC_Global_Days_Policy_Raw.txt",
        "pdf_url": "https://www.uhcprovider.com/content/dam/provider/docs/public/policies/comm-reimbursement/COMM-Global-Days-Policy.pdf",
        "attachment_urls": [],  # Attachments provided manually (converted to Excel)
    },
}


# =============================================================================
# Batch Processing Result Tracking
# =============================================================================

class BatchResult:
    """Track results for a single policy processing"""
    def __init__(self, policy_name: str, policy_id: str):
        self.policy_name = policy_name
        self.policy_id = policy_id
        self.started_at = datetime.now()
        self.completed_at = None
        self.steps = {}
        self.errors = []
        self.files_created = []
        
    def log_step(self, step: str, success: bool, details: str = ""):
        self.steps[step] = {"success": success, "details": details}
        if not success:
            self.errors.append(f"{step}: {details}")
    
    def complete(self):
        self.completed_at = datetime.now()
    
    def to_dict(self) -> dict:
        return {
            "policy_name": self.policy_name,
            "policy_id": self.policy_id,
            "started_at": self.started_at.isoformat(),
            "completed_at": self.completed_at.isoformat() if self.completed_at else None,
            "duration_seconds": (self.completed_at - self.started_at).total_seconds() if self.completed_at else None,
            "steps": self.steps,
            "errors": self.errors,
            "files_created": self.files_created,
            "success": len(self.errors) == 0,
        }


# =============================================================================
# Utility Functions
# =============================================================================

def download_attachment(url: str, save_path: Path) -> bool:
    """Download attachment from URL"""
    try:
        print(f"    Downloading: {url}")
        response = requests.get(url, timeout=30)
        response.raise_for_status()
        
        save_path.parent.mkdir(parents=True, exist_ok=True)
        with open(save_path, 'wb') as f:
            f.write(response.content)
        
        print(f"    [OK] Saved to: {save_path}")
        return True
    except Exception as e:
        print(f"    [ERROR] Download failed: {e}")
        return False


def extract_attachment_name_from_url(url: str) -> str:
    """Extract attachment name from URL"""
    filename = url.split("/")[-1]
    name = filename.replace(".xlsx", "").replace(".csv", "").replace(".pdf", "")
    name = name.replace("-", "_").replace(" ", "_")
    return name


# =============================================================================
# Main Processing Pipeline
# =============================================================================

def process_single_policy(
    policy_name: str,
    policy_config: dict,
    data_dir: Path,
    output_dir: Path,
    skip_neo4j: bool = False,
) -> BatchResult:
    """
    Process a single policy through the complete pipeline.
    """
    result = BatchResult(policy_name, policy_config["policy_id"])
    policy_id = policy_config["policy_id"]
    
    print("\n" + "=" * 70)
    print(f"PROCESSING POLICY: {policy_name}")
    print(f"Policy ID: {policy_id}")
    print("=" * 70)
    
    # =========================================================================
    # Step 1: Read Raw Text
    # =========================================================================
    print("\n[1/6] Reading raw policy text...")
    
    raw_text_path = data_dir / policy_config["raw_text_file"]
    if not raw_text_path.exists():
        result.log_step("raw_text", False, f"File not found: {raw_text_path}")
        result.complete()
        return result
    
    with open(raw_text_path, "r", encoding="utf-8") as f:
        raw_text = f.read()
    
    print(f"  [OK] Loaded {len(raw_text):,} characters")
    result.log_step("raw_text", True, f"{len(raw_text)} chars")
    
    # =========================================================================
    # Step 2: Download Attachments
    # =========================================================================
    print("\n[2/6] Processing attachments...")
    
    attachment_files = []
    attachment_metadata = []
    
    policy_attachment_dir = ATTACHMENTS_DIR / policy_id
    policy_attachment_dir.mkdir(parents=True, exist_ok=True)
    
    if policy_config["attachment_urls"]:
        for url in policy_config["attachment_urls"]:
            att_name = extract_attachment_name_from_url(url)
            ext = url.split(".")[-1]
            local_path = policy_attachment_dir / f"{policy_name}_attachment_{att_name}.{ext}"
            
            if not local_path.exists():
                if download_attachment(url, local_path):
                    attachment_files.append(str(local_path))
                    result.files_created.append(str(local_path))
            else:
                print(f"  [OK] Attachment exists: {local_path.name}")
                attachment_files.append(str(local_path))
        
        result.log_step("attachments", True, f"Downloaded {len(attachment_files)} attachments")
    else:
        # Manual attachment mode: load any existing files in the policy attachment directory
        allowed_ext = {".xlsx", ".xls", ".csv"}
        local_files = [f for f in policy_attachment_dir.glob("*.*") if f.suffix.lower() in allowed_ext]
        if local_files:
            for f in local_files:
                attachment_files.append(str(f))
            print(f"  [OK] Found {len(local_files)} local attachments (filtered)")
            result.log_step("attachments", True, f"Local {len(local_files)} attachments")
        else:
            print("  No attachments found")
            result.log_step("attachments", True, "No attachments")
    
    # =========================================================================
    # Step 3: Generate Attachment Metadata
    # =========================================================================
    print("\n[3/6] Generating attachment metadata...")
    
    if attachment_files:
        try:
            processor = AttachmentProcessor()
            for i, att_path in enumerate(attachment_files, 1):
                try:
                    att = processor.process(
                        file_path=att_path,
                        policy_id=policy_id,
                        attachment_seq=i,
                    )
                    attachment_metadata.append(att.model_dump(mode="json"))
                    print(f"  [OK] {att.attachment_name}")
                except Exception as e:
                    print(f"  [WARN] Could not process {att_path}: {e}")
            
            result.log_step("attachment_metadata", True, f"{len(attachment_metadata)} processed")
        except Exception as e:
            print(f"  [ERROR] Attachment processing error: {e}")
            result.log_step("attachment_metadata", False, str(e))
    else:
        result.log_step("attachment_metadata", True, "No attachments")
    
    # =========================================================================
    # Step 4: Discover Denial Rules & Fraud Tactics
    # =========================================================================
    print("\n[4/6] Discovering denial rules and fraud tactics...")
    
    try:
        discovery = PatternDiscovery()
        discovery_result = discovery.discover(
            raw_policy_text=raw_text,
            attachment_files=attachment_files,
            policy_id=policy_id,
        )
        
        # Generate markdown
        from processors.markdown_generator import MarkdownGenerator
        generator = MarkdownGenerator()
        
        markdown_path = output_dir / f"{policy_id}_Denial_Rules.md"
        markdown = generator.generate(discovery_result, str(markdown_path))
        result.files_created.append(str(markdown_path))
        
        print(f"  [OK] Discovered {len(discovery_result.denial_rules)} rules, {len(discovery_result.fraud_tactics)} tactics")
        result.log_step("discovery", True, f"{len(discovery_result.denial_rules)} rules, {len(discovery_result.fraud_tactics)} tactics")
        
    except Exception as e:
        print(f"  [ERROR] Discovery error: {e}")
        result.log_step("discovery", False, str(e))
        result.complete()
        return result
    
    # =========================================================================
    # Step 5: Extract to JSON
    # =========================================================================
    print("\n[5/6] Extracting to structured JSON...")
    
    try:
        # Read the generated markdown
        with open(markdown_path, "r", encoding="utf-8") as f:
            denial_rules_text = f.read()
        
        # Run extraction workflow
        extraction_result = run_extraction(
            denial_rules_text=denial_rules_text,
            raw_policy_text=raw_text,
            attachment_metadata=attachment_metadata,
            policy_id=policy_id,
        )
        
        json_path = output_dir / f"extracted_{policy_id}.json"
        result.files_created.append(str(json_path))
        
        is_valid = extraction_result.get("is_valid", False)
        print(f"  [OK] Extraction complete (valid={is_valid})")
        result.log_step("extraction", True, f"valid={is_valid}")
        
    except Exception as e:
        print(f"  [ERROR] Extraction error: {e}")
        result.log_step("extraction", False, str(e))
    
    # =========================================================================
    # Step 6: Load to Neo4j
    # =========================================================================
    print("\n[6/6] Loading to Neo4j...")
    
    if skip_neo4j:
        print("  [SKIP] Neo4j loading skipped")
        result.log_step("neo4j", True, "skipped")
    else:
        neo4j_stored = extraction_result.get("neo4j_stored", False)
        if neo4j_stored:
            print("  [OK] Data stored in Neo4j")
            result.log_step("neo4j", True, "stored")
        else:
            print("  [WARN] Neo4j storage failed or unavailable")
            result.log_step("neo4j", False, "not stored")
    
    result.complete()
    return result


def run_batch(
    policies: List[str] = None,
    skip_neo4j: bool = False,
) -> Dict[str, BatchResult]:
    """
    Run batch processing on multiple policies.
    
    Args:
        policies: List of policy names to process (None = all)
        skip_neo4j: Skip Neo4j loading step
        
    Returns:
        Dict of policy_name -> BatchResult
    """
    print("\n" + "=" * 70)
    print("UHC POLICY BATCH PROCESSOR")
    print(f"Started: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 70)
    
    # Set paths
    data_dir = Path(__file__).parent / "data"
    output_dir = Path(OUTPUT_DIR)
    output_dir.mkdir(parents=True, exist_ok=True)
    
    # Select policies to process
    if policies:
        to_process = {k: v for k, v in POLICIES.items() if k in policies}
    else:
        to_process = POLICIES
    
    print(f"\nProcessing {len(to_process)} policies:")
    for name in to_process.keys():
        print(f"  - {name}")
    
    results = {}
    
    for policy_name, policy_config in to_process.items():
        try:
            result = process_single_policy(
                policy_name=policy_name,
                policy_config=policy_config,
                data_dir=data_dir,
                output_dir=output_dir,
                skip_neo4j=skip_neo4j,
            )
            results[policy_name] = result
            
            # Brief pause between policies
            time.sleep(2)
            
        except Exception as e:
            print(f"\n[ERROR] Failed to process {policy_name}: {e}")
            result = BatchResult(policy_name, policy_config["policy_id"])
            result.log_step("pipeline", False, str(e))
            result.complete()
            results[policy_name] = result
    
    # =========================================================================
    # Summary Report
    # =========================================================================
    print("\n" + "=" * 70)
    print("BATCH PROCESSING COMPLETE")
    print("=" * 70)
    
    summary = {
        "total_policies": len(results),
        "successful": sum(1 for r in results.values() if len(r.errors) == 0),
        "failed": sum(1 for r in results.values() if len(r.errors) > 0),
        "completed_at": datetime.now().isoformat(),
        "results": {name: r.to_dict() for name, r in results.items()},
    }
    
    print(f"\nTotal: {summary['total_policies']}")
    print(f"Successful: {summary['successful']}")
    print(f"Failed: {summary['failed']}")
    
    print("\nPer-Policy Summary:")
    for name, result in results.items():
        status = "OK" if len(result.errors) == 0 else "FAILED"
        duration = (result.completed_at - result.started_at).total_seconds() if result.completed_at else 0
        print(f"  [{status}] {name} ({duration:.1f}s)")
        if result.errors:
            for error in result.errors:
                print(f"       Error: {error}")
    
    # Save summary report
    summary_path = output_dir / "batch_summary.json"
    with open(summary_path, "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2, default=str)
    print(f"\nSummary saved to: {summary_path}")
    
    return results


# =============================================================================
# CLI Entry Point
# =============================================================================

def main():
    parser = argparse.ArgumentParser(
        description="Batch process UHC policies through the complete pipeline",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Process all 9 policies
  python batch_processor.py --all
  
  # Process specific policy
  python batch_processor.py --policy Acupuncture
  
  # Process multiple policies
  python batch_processor.py --policy Acupuncture --policy B_Bundle_Codes
  
  # Skip Neo4j loading (JSON only)
  python batch_processor.py --all --skip-neo4j

Available policies:
  - Acupuncture
  - Add_On_Codes
  - Advanced_Practice_Providers
  - After_Hours_Weekend_Care
  - Age_Based_Codes
  - Assistant_Surgery
  - B_Bundle_Codes
  - Bilateral_Procedures
  - CLIA_ID_Requirements
        """
    )
    
    parser.add_argument(
        "--all", "-a",
        action="store_true",
        help="Process all 9 policies"
    )
    parser.add_argument(
        "--policy", "-p",
        action="append",
        choices=list(POLICIES.keys()),
        help="Process specific policy (can specify multiple)"
    )
    parser.add_argument(
        "--skip-neo4j",
        action="store_true",
        help="Skip Neo4j loading step"
    )
    parser.add_argument(
        "--list",
        action="store_true",
        help="List available policies and exit"
    )
    
    args = parser.parse_args()
    
    if args.list:
        print("Available policies:")
        for name, config in POLICIES.items():
            print(f"  {name}: {config['policy_id']}")
        return 0
    
    if args.all:
        run_batch(policies=None, skip_neo4j=args.skip_neo4j)
    elif args.policy:
        run_batch(policies=args.policy, skip_neo4j=args.skip_neo4j)
    else:
        parser.print_help()
        return 1
    
    return 0


if __name__ == "__main__":
    sys.exit(main())
