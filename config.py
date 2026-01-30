"""
Configuration for Policy Ontology Extraction System
"""
import os
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# =============================================================================
# API Keys
# =============================================================================
ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY", "")

# =============================================================================
# Model Configuration
# =============================================================================
CLAUDE_MODEL = "claude-sonnet-4-20250514"
CLAUDE_MAX_TOKENS = 32768  # High limit for exhaustive discovery
CLAUDE_TEMPERATURE = 0.0  # Deterministic for extraction

# =============================================================================
# Neo4j Configuration
# =============================================================================
NEO4J_URI = os.getenv("NEO4J_URI", "bolt://localhost:7687")
NEO4J_USER = os.getenv("NEO4J_USER", "neo4j")
NEO4J_PASSWORD = os.getenv("NEO4J_PASSWORD", "SwastikaSohan@2014")
NEO4J_DATABASE = os.getenv("NEO4J_DATABASE", "policydb")

# =============================================================================
# Paths
# =============================================================================
BASE_DIR = Path(__file__).parent
KG_DIR = BASE_DIR / "kg"
ATTACHMENTS_DIR = KG_DIR / "attachments"
OUTPUT_DIR = BASE_DIR / "output"
PROMPTS_DIR = BASE_DIR / "prompts"

# Create directories if they don't exist
for dir_path in [KG_DIR, ATTACHMENTS_DIR, OUTPUT_DIR]:
    dir_path.mkdir(parents=True, exist_ok=True)

# =============================================================================
# Extraction Settings
# =============================================================================
MAX_VALIDATION_RETRIES = 2
ATTACHMENT_SAMPLE_ROWS = 3

# =============================================================================
# Prompt Caching
# =============================================================================
PROMPT_CACHE_TTL = "1h"  # 1 hour cache for ontology schema
ENABLE_PROMPT_CACHING = True
