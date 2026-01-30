"""Query Neo4j to verify stored data"""
from neo4j import GraphDatabase

driver = GraphDatabase.driver("bolt://localhost:7687", auth=("neo4j", "SwastikaSohan@2014"))

with driver.session(database="policydb") as session:
    print("=" * 60)
    print("NEO4J DATA VERIFICATION")
    print("=" * 60)
    
    # Count nodes
    result = session.run("MATCH (p:Policy) RETURN count(p) as cnt")
    print(f"Policies: {result.single()['cnt']}")
    
    result = session.run("MATCH (dr:DenialRule) RETURN count(dr) as cnt")
    print(f"Denial Rules: {result.single()['cnt']}")
    
    result = session.run("MATCH (t:Tactic) RETURN count(t) as cnt")
    print(f"Tactics: {result.single()['cnt']}")
    
    result = session.run("MATCH (h:HCPCSCode) RETURN count(h) as cnt")
    print(f"HCPCS Codes: {result.single()['cnt']}")
    
    result = session.run("MATCH (c:CPTCode) RETURN count(c) as cnt")
    print(f"CPT Codes: {result.single()['cnt']}")
    
    result = session.run("MATCH (m:Modifier) RETURN count(m) as cnt")
    print(f"Modifiers: {result.single()['cnt']}")
    
    result = session.run("MATCH (a:Attachment) RETURN count(a) as cnt")
    print(f"Attachments: {result.single()['cnt']}")
    
    # Show policy
    result = session.run("MATCH (p:Policy) RETURN p.policy_id, p.policy_name LIMIT 1")
    rec = result.single()
    if rec:
        print(f"\nPolicy: {rec['p.policy_id']} - {rec['p.policy_name']}")
    
    # Show attachments
    print("\nAttachments:")
    result = session.run("MATCH (a:Attachment) RETURN a.attachment_id, a.attachment_name, a.data_type, a.row_count")
    for rec in result:
        print(f"  {rec['a.attachment_id']}: {rec['a.attachment_name']}")
        print(f"    Type: {rec['a.data_type']}, Rows: {rec['a.row_count']}")
    
    # Show HAS_ATTACHMENT relationship
    print("\nPolicy -> Attachment Relationships:")
    result = session.run("MATCH (p:Policy)-[r:HAS_ATTACHMENT]->(a:Attachment) RETURN p.policy_id, a.attachment_id, a.attachment_name")
    for rec in result:
        print(f"  {rec['p.policy_id']} -[HAS_ATTACHMENT]-> {rec['a.attachment_id']}")
    
    # Show denial rules
    print("\nDenial Rules:")
    result = session.run("MATCH (dr:DenialRule) RETURN dr.rule_id, dr.rule_name ORDER BY dr.rule_id")
    for rec in result:
        print(f"  {rec['dr.rule_id']}: {rec['dr.rule_name']}")
    
    # Show tactics
    print("\nFraud Tactics:")
    result = session.run("MATCH (t:Tactic) RETURN t.tactic_id, t.tactic_name ORDER BY t.tactic_id")
    for rec in result:
        print(f"  {rec['t.tactic_id']}: {rec['t.tactic_name']}")
    
    # Count relationships
    result = session.run("MATCH ()-[r]->() RETURN count(r) as cnt")
    print(f"\nTotal Relationships: {result.single()['cnt']}")

driver.close()
print("\n[OK] Neo4j verification complete!")
