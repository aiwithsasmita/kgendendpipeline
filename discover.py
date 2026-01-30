"""
Pattern Discovery CLI - Entry point for discovering denial rules and fraud tactics

Usage:
    python discover.py --raw-text policy.txt --attachments att1.csv att2.xlsx --policy-id 2026R0123A

This script:
1. Processes all attachments (generates LLM metadata)
2. Parses raw policy text
3. Discovers denial rules and fraud tactics using LLM
4. Links attachment codes to rules/tactics
5. Generates structured markdown output
"""
import argparse
import sys
from pathlib import Path
from datetime import datetime

# Add parent to path for imports
sys.path.insert(0, str(Path(__file__).parent))

from config import OUTPUT_DIR
from processors.pattern_discovery import PatternDiscovery
from processors.markdown_generator import MarkdownGenerator


def main():
    """Main entry point for pattern discovery"""
    parser = argparse.ArgumentParser(
        description="Pattern Discovery Agent - Discover denial rules and fraud tactics from policy text",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Basic discovery
  python discover.py --raw-text data/UHC_Ambulance_Policy_Raw.txt
  
  # With attachments
  python discover.py --raw-text policy.txt --attachments codes1.csv codes2.xlsx
  
  # Full example
  python discover.py \\
    --raw-text data/UHC_Ambulance_Policy_Raw.txt \\
    --attachments data/Ambulance_Bundled_Codes.csv \\
    --policy-id 2026R0123A \\
    --output output/UHC_Ambulance_Rules_AUTO.md
        """
    )
    
    parser.add_argument(
        "--raw-text", "-r",
        required=True,
        help="Path to raw policy text file"
    )
    parser.add_argument(
        "--attachments", "-a",
        nargs="*",
        default=[],
        help="Paths to attachment files (CSV/Excel)"
    )
    parser.add_argument(
        "--policy-id", "-p",
        default="",
        help="Policy ID (will be extracted from text if not provided)"
    )
    parser.add_argument(
        "--output", "-o",
        default="",
        help="Output path for generated markdown (default: output/{policy_id}_Denial_Rules.md)"
    )
    parser.add_argument(
        "--run-extraction",
        action="store_true",
        help="Also run the extraction workflow after generating markdown"
    )
    
    args = parser.parse_args()
    
    print("=" * 70)
    print("PATTERN DISCOVERY AGENT")
    print(f"Started: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 70)
    
    # =========================================================================
    # Step 1: Read raw policy text
    # =========================================================================
    print("\n[1/4] Reading raw policy text...")
    
    raw_text_path = Path(args.raw_text)
    if not raw_text_path.exists():
        print(f"[ERROR] File not found: {raw_text_path}")
        sys.exit(1)
    
    with open(raw_text_path, "r", encoding="utf-8") as f:
        raw_text = f.read()
    
    print(f"  Loaded {len(raw_text):,} characters from {raw_text_path.name}")
    
    # =========================================================================
    # Step 2: Validate attachments
    # =========================================================================
    print("\n[2/4] Validating attachments...")
    
    valid_attachments = []
    for att_path in args.attachments:
        path = Path(att_path)
        if path.exists():
            valid_attachments.append(str(path))
            print(f"  [OK] {path.name}")
        else:
            print(f"  [WARN] Not found: {att_path}")
    
    print(f"  Found {len(valid_attachments)} valid attachment(s)")
    
    # =========================================================================
    # Step 3: Run pattern discovery
    # =========================================================================
    print("\n[3/4] Running pattern discovery...")
    
    discovery = PatternDiscovery()
    result = discovery.discover(
        raw_policy_text=raw_text,
        attachment_files=valid_attachments,
        policy_id=args.policy_id,
    )
    
    # =========================================================================
    # Step 4: Generate markdown output
    # =========================================================================
    print("\n[4/4] Generating markdown output...")
    
    # Determine output path
    if args.output:
        output_path = Path(args.output)
    else:
        output_dir = Path(OUTPUT_DIR)
        output_dir.mkdir(parents=True, exist_ok=True)
        output_path = output_dir / f"{result.policy_id}_Denial_Rules.md"
    
    # Ensure output directory exists
    output_path.parent.mkdir(parents=True, exist_ok=True)
    
    # Generate markdown
    generator = MarkdownGenerator()
    markdown = generator.generate(result, str(output_path))
    
    # =========================================================================
    # Summary
    # =========================================================================
    print("\n" + "=" * 70)
    print("PATTERN DISCOVERY COMPLETE")
    print("=" * 70)
    print(f"Policy ID: {result.policy_id}")
    print(f"Policy Name: {result.policy_name}")
    print(f"Denial Rules Discovered: {len(result.denial_rules)}")
    print(f"Fraud Tactics Discovered: {len(result.fraud_tactics)}")
    print(f"Attachments Processed: {len(result.attachments)}")
    print(f"Output: {output_path}")
    
    # List discovered rules
    if result.denial_rules:
        print("\nDenial Rules:")
        for rule in result.denial_rules:
            print(f"  {rule.rule_id}: {rule.rule_name}")
    
    if result.fraud_tactics:
        print("\nFraud Tactics:")
        for tactic in result.fraud_tactics:
            print(f"  {tactic.tactic_id}: {tactic.tactic_name} [{tactic.risk_level}]")
    
    print(f"\nCompleted: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    
    # =========================================================================
    # Optional: Run extraction workflow
    # =========================================================================
    if args.run_extraction:
        print("\n" + "=" * 70)
        print("RUNNING EXTRACTION WORKFLOW")
        print("=" * 70)
        
        from graph.workflow import run_extraction
        
        # Read the generated markdown
        with open(output_path, "r", encoding="utf-8") as f:
            denial_rules_text = f.read()
        
        # Get attachment metadata
        attachment_metadata = [att for att in result.attachments]
        
        # Run extraction
        extraction_result = run_extraction(
            denial_rules_text=denial_rules_text,
            raw_policy_text=raw_text,
            attachment_metadata=attachment_metadata,
            policy_id=result.policy_id,
        )
        
        print(f"\nExtraction Valid: {extraction_result.get('is_valid', False)}")
        print(f"Neo4j Stored: {extraction_result.get('neo4j_stored', False)}")
        print(f"JSON Saved: {extraction_result.get('json_saved', False)}")
    
    return 0


if __name__ == "__main__":
    sys.exit(main())
