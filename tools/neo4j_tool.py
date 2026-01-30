"""
Neo4j Tool - Stores extracted entities and relationships in Neo4j policydb

Provides methods to:
- Store Policy, DenialRule, Tactic, Code nodes
- Create relationships between nodes
- Query existing data
"""
from typing import Optional, List, Dict, Any
from neo4j import GraphDatabase
from neo4j.exceptions import ServiceUnavailable

import sys
from pathlib import Path
sys.path.append(str(Path(__file__).parent.parent))

from config import NEO4J_URI, NEO4J_USER, NEO4J_PASSWORD, NEO4J_DATABASE
from schemas.ontology_models import (
    Policy,
    DenialRule,
    Tactic,
    CPTCode,
    HCPCSCode,
    Modifier,
    Attachment,
    Relationship,
    ExtractionOutput,
)


class Neo4jTool:
    """
    Tool for storing policy extraction data in Neo4j.
    """
    
    def __init__(
        self,
        uri: str = NEO4J_URI,
        user: str = NEO4J_USER,
        password: str = NEO4J_PASSWORD,
        database: str = NEO4J_DATABASE,
    ):
        """Initialize Neo4j connection"""
        self.uri = uri
        self.user = user
        self.password = password
        self.database = database
        self._driver = None
        
    @property
    def driver(self):
        """Lazy-load driver"""
        if self._driver is None:
            self._driver = GraphDatabase.driver(
                self.uri,
                auth=(self.user, self.password)
            )
        return self._driver
    
    def close(self):
        """Close the driver connection"""
        if self._driver:
            self._driver.close()
            self._driver = None
    
    def test_connection(self) -> bool:
        """Test if Neo4j is reachable"""
        try:
            with self.driver.session(database=self.database) as session:
                session.run("RETURN 1")
            print(f"[OK] Connected to Neo4j at {self.uri}")
            return True
        except ServiceUnavailable:
            print(f"[ERROR] Cannot connect to Neo4j at {self.uri}")
            return False
        except Exception as e:
            print(f"[ERROR] Neo4j connection error: {e}")
            return False
    
    def store_all(self, extraction: ExtractionOutput) -> Dict[str, int]:
        """
        Store all extracted data in Neo4j.
        
        Args:
            extraction: Complete extraction output
            
        Returns:
            Dict with counts of stored entities
        """
        counts = {
            "policies": 0,
            "denial_rules": 0,
            "tactics": 0,
            "cpt_codes": 0,
            "hcpcs_codes": 0,
            "modifiers": 0,
            "attachments": 0,
            "relationships": 0,
        }
        
        with self.driver.session(database=self.database) as session:
            # Store Policy
            if extraction.policy:
                self._store_policy(session, extraction.policy)
                counts["policies"] = 1
            
            # Store Denial Rules
            for rule in extraction.denial_rules:
                self._store_denial_rule(session, rule)
                counts["denial_rules"] += 1
            
            # Store Tactics
            for tactic in extraction.tactics:
                self._store_tactic(session, tactic)
                counts["tactics"] += 1
            
            # Store CPT Codes
            for code in extraction.cpt_codes:
                self._store_cpt_code(session, code)
                counts["cpt_codes"] += 1
            
            # Store HCPCS Codes
            for code in extraction.hcpcs_codes:
                self._store_hcpcs_code(session, code)
                counts["hcpcs_codes"] += 1
            
            # Store Modifiers
            for modifier in extraction.modifiers:
                self._store_modifier(session, modifier)
                counts["modifiers"] += 1
            
            # Store Attachments
            for attachment in extraction.attachments:
                self._store_attachment(session, attachment)
                counts["attachments"] += 1
            
            # Create Relationships
            for rel in extraction.relationships:
                self._store_relationship(session, rel)
                counts["relationships"] += 1
        
        print(f"[OK] Stored in Neo4j: {counts}")
        return counts
    
    def _store_policy(self, session, policy: Policy):
        """Store a Policy node"""
        query = """
        MERGE (p:Policy {policy_id: $policy_id})
        SET p.policy_name = $policy_name,
            p.policy_type = $policy_type,
            p.version = $version,
            p.issuer = $issuer,
            p.effective_date = $effective_date,
            p.summary = $summary,
            p.source_url = $source_url,
            p.updated_at = datetime()
        """
        session.run(query, **policy.model_dump(exclude={"extracted_text", "created_at"}))
    
    def _store_denial_rule(self, session, rule: DenialRule):
        """Store a DenialRule node"""
        query = """
        MERGE (dr:DenialRule {rule_id: $rule_id})
        SET dr.rule_name = $rule_name,
            dr.rule_description = $rule_description,
            dr.rule_type = $rule_type,
            dr.condition = $condition,
            dr.detection_logic = $detection_logic,
            dr.denial_reason_code = $denial_reason_code,
            dr.simulated_example = $simulated_example,
            dr.active = $active,
            dr.updated_at = datetime()
        """
        params = rule.model_dump(exclude={"applicable_codes", "applicable_modifiers"})
        session.run(query, **params)
    
    def _store_tactic(self, session, tactic: Tactic):
        """Store a Tactic node"""
        query = """
        MERGE (t:Tactic {tactic_id: $tactic_id})
        SET t.tactic_name = $tactic_name,
            t.tactic_description = $tactic_description,
            t.tactic_type = $tactic_type,
            t.condition = $condition,
            t.detection_logic = $detection_logic,
            t.simulated_example = $simulated_example,
            t.risk_level = $risk_level,
            t.active = $active,
            t.updated_at = datetime()
        """
        params = tactic.model_dump(exclude={"exploited_codes", "misused_modifiers", "action_steps", "cost_impact", "tactic_reason_code"})
        session.run(query, **params)
    
    def _store_cpt_code(self, session, code: CPTCode):
        """Store a CPTCode node"""
        query = """
        MERGE (c:CPTCode {code: $code})
        SET c.description = $description,
            c.updated_at = datetime()
        """
        session.run(query, **code.model_dump(exclude={"relative_value_units"}))
    
    def _store_hcpcs_code(self, session, code: HCPCSCode):
        """Store an HCPCSCode node"""
        query = """
        MERGE (h:HCPCSCode {code: $code})
        SET h.description = $description,
            h.updated_at = datetime()
        """
        session.run(query, **code.model_dump(exclude={"level"}))
    
    def _store_modifier(self, session, modifier: Modifier):
        """Store a Modifier node"""
        query = """
        MERGE (m:Modifier {code: $code})
        SET m.description = $description,
            m.usage_notes = $usage_notes,
            m.updated_at = datetime()
        """
        session.run(query, **modifier.model_dump())
    
    def _store_attachment(self, session, attachment: Attachment):
        """Store an Attachment node"""
        query = """
        MERGE (a:Attachment {attachment_id: $attachment_id})
        SET a.policy_id = $policy_id,
            a.attachment_name = $attachment_name,
            a.attachment_description = $attachment_description,
            a.file_path = $file_path,
            a.data_type = $data_type,
            a.row_count = $row_count,
            a.updated_at = datetime()
        """
        params = {
            "attachment_id": attachment.attachment_id,
            "policy_id": attachment.policy_id,
            "attachment_name": attachment.attachment_name,
            "attachment_description": attachment.attachment_description,
            "file_path": attachment.file_path,
            "data_type": attachment.data_type.value,
            "row_count": attachment.row_count,
        }
        session.run(query, **params)
    
    def _store_relationship(self, session, rel: Relationship):
        """Store a relationship between two nodes"""
        # Determine node labels based on ID patterns
        from_label = self._get_label_from_id(rel.from_id)
        to_label = self._get_label_from_id(rel.to_id)
        
        # Build dynamic query
        query = f"""
        MATCH (a:{from_label} {{{'policy_id' if from_label == 'Policy' else 'rule_id' if from_label == 'DenialRule' else 'tactic_id' if from_label == 'Tactic' else 'attachment_id' if from_label == 'Attachment' else 'code'}: $from_id}})
        MATCH (b:{to_label} {{{'policy_id' if to_label == 'Policy' else 'rule_id' if to_label == 'DenialRule' else 'tactic_id' if to_label == 'Tactic' else 'attachment_id' if to_label == 'Attachment' else 'code'}: $to_id}})
        MERGE (a)-[r:{rel.relationship_type}]->(b)
        """
        
        try:
            session.run(query, from_id=rel.from_id, to_id=rel.to_id)
        except Exception as e:
            print(f"Warning: Could not create relationship {rel.from_id} -[{rel.relationship_type}]-> {rel.to_id}: {e}")
    
    def _get_label_from_id(self, node_id: str) -> str:
        """Determine node label based on ID pattern"""
        if node_id.startswith("ATT-"):
            return "Attachment"
        elif "-FT" in node_id:
            return "Tactic"
        elif "-" in node_id and any(c.isalpha() for c in node_id.split("-")[0]):
            # Pattern like AMB-001, DT-001 = DenialRule
            # Pattern like 2026R0123A = Policy
            if node_id[0].isdigit():
                return "Policy"
            return "DenialRule"
        elif node_id[0].isalpha() and len(node_id) == 5:
            # HCPCS like A0427, G0480
            return "HCPCSCode"
        elif node_id.isdigit() and len(node_id) == 5:
            # CPT like 99213
            return "CPTCode"
        elif len(node_id) <= 3:
            # Modifier like 25, 59, RH
            return "Modifier"
        else:
            # Default to Policy for policy IDs
            return "Policy"


# =============================================================================
# CLI Usage
# =============================================================================

if __name__ == "__main__":
    tool = Neo4jTool()
    tool.test_connection()
