"""
Main Entry Point - Policy Ontology Extraction System

This script orchestrates the full extraction workflow:
1. Process attachments (Excel/CSV) to generate metadata
2. Run LangGraph extraction workflow
3. Validate and store in Neo4j + JSON

Usage:
    python main.py --denial-rules path/to/rules.md --policy-id POLICY-ID
    python main.py --denial-rules rules.md --attachments file1.xlsx file2.csv
"""
import argparse
import sys
from pathlib import Path
from datetime import datetime

# Add parent to path for imports
sys.path.insert(0, str(Path(__file__).parent))

from config import OUTPUT_DIR
from processors.attachment_processor import AttachmentProcessor
from graph.workflow import run_extraction


def main():
    """Main entry point"""
    parser = argparse.ArgumentParser(
        description="Policy Ontology Extraction System",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Basic extraction
  python main.py --denial-rules UHC_Ambulance_Denial_Rules.md
  
  # With attachments
  python main.py --denial-rules rules.md --attachments bundled_codes.xlsx
  
  # Full example
  python main.py \\
    --denial-rules UHC_Ambulance_Denial_Rules.md \\
    --raw-text policy_text.txt \\
    --attachments Ambulance_Bundled_Codes.xlsx \\
    --policy-id 2026R0123A
        """
    )
    
    parser.add_argument(
        "--denial-rules", "-d",
        required=True,
        help="Path to denial rules markdown file"
    )
    parser.add_argument(
        "--raw-text", "-r",
        default="",
        help="Path to raw policy text file (optional)"
    )
    parser.add_argument(
        "--attachments", "-a",
        nargs="*",
        default=[],
        help="Paths to attachment files (Excel/CSV)"
    )
    parser.add_argument(
        "--policy-id", "-p",
        default="",
        help="Policy ID (will be extracted from content if not provided)"
    )
    parser.add_argument(
        "--skip-neo4j",
        action="store_true",
        help="Skip Neo4j storage (JSON only)"
    )
    
    args = parser.parse_args()
    
    print("="*70)
    print("POLICY ONTOLOGY EXTRACTION SYSTEM")
    print(f"Started: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("="*70)
    
    # =========================================================================
    # Step 1: Read denial rules
    # =========================================================================
    print("\n[1/4] Reading denial rules...")
    
    denial_rules_path = Path(args.denial_rules)
    if not denial_rules_path.exists():
        print(f"[ERROR] File not found: {denial_rules_path}")
        sys.exit(1)
    
    with open(denial_rules_path, "r", encoding="utf-8") as f:
        denial_rules_text = f.read()
    
    print(f"[OK] Loaded {len(denial_rules_text):,} characters from {denial_rules_path.name}")
    
    # Try to extract policy ID from content if not provided
    policy_id = args.policy_id
    if not policy_id:
        # Look for patterns like "Policy Number: 2026R0123A"
        import re
        match = re.search(r"Policy Number[:\s]+([A-Z0-9]+)", denial_rules_text)
        if match:
            policy_id = match.group(1)
            print(f"[OK] Extracted policy ID: {policy_id}")
    
    # =========================================================================
    # Step 2: Read raw policy text (optional)
    # =========================================================================
    raw_policy_text = ""
    if args.raw_text:
        print("\n[2/4] Reading raw policy text...")
        raw_path = Path(args.raw_text)
        if raw_path.exists():
            with open(raw_path, "r", encoding="utf-8") as f:
                raw_policy_text = f.read()
            print(f"[OK] Loaded {len(raw_policy_text):,} characters from {raw_path.name}")
        else:
            print(f"[WARN] Raw text file not found: {raw_path}")
    else:
        print("\n[2/4] No raw policy text provided (skipping)")
    
    # =========================================================================
    # Step 3: Process attachments
    # =========================================================================
    attachment_metadata = []
    if args.attachments:
        print(f"\n[3/4] Processing {len(args.attachments)} attachment(s)...")
        
        processor = AttachmentProcessor()
        
        for i, att_path in enumerate(args.attachments, 1):
            att_path = Path(att_path)
            if not att_path.exists():
                print(f"  [WARN] Attachment not found: {att_path}")
                continue
            
            try:
                attachment = processor.process(
                    file_path=str(att_path),
                    policy_id=policy_id or "UNKNOWN",
                    attachment_seq=i,
                )
                attachment_metadata.append(attachment.model_dump(mode="json"))
                print(f"  [OK] Processed: {attachment.attachment_name}")
            except Exception as e:
                print(f"  [ERROR] Error processing {att_path}: {e}")
    else:
        print("\n[3/4] No attachments provided (skipping)")
    
    # =========================================================================
    # Step 4: Run extraction workflow
    # =========================================================================
    print("\n[4/4] Running extraction workflow...")
    
    result = run_extraction(
        denial_rules_text=denial_rules_text,
        raw_policy_text=raw_policy_text,
        attachment_metadata=attachment_metadata,
        policy_id=policy_id,
    )
    
    # =========================================================================
    # Summary
    # =========================================================================
    print("\n" + "="*70)
    print("EXTRACTION COMPLETE")
    print("="*70)
    print(f"Policy ID: {policy_id or 'N/A'}")
    print(f"Valid: {result.get('is_valid', False)}")
    print(f"Neo4j stored: {result.get('neo4j_stored', False)}")
    print(f"JSON saved: {result.get('json_saved', False)}")
    print(f"Output directory: {OUTPUT_DIR}")
    
    if result.get('validation_report'):
        report = result['validation_report']
        print(f"\nValidation Report:")
        print(f"  - Total nodes: {report.get('total_nodes', 0)}")
        print(f"  - Errors found: {report.get('errors_found', 0)}")
        print(f"  - Fixed: {report.get('fixed', 0)}")
        print(f"  - Retries: {report.get('retry_count', 0)}")
    
    print(f"\nCompleted: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    
    return 0 if result.get('is_valid') else 1


if __name__ == "__main__":
    sys.exit(main())
