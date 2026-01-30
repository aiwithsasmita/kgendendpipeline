"""Check Neo4j for attachments and other data"""
from tools.neo4j_tool import Neo4jTool

tool = Neo4jTool()
if tool.test_connection():
    with tool.driver.session(database=tool.database) as session:
        # Check attachments
        result = session.run('MATCH (a:Attachment) RETURN a.attachment_id, a.attachment_name, a.policy_id, a.data_type, a.row_count LIMIT 20')
        attachments = list(result)
        print(f'\n=== ATTACHMENTS IN NEO4J ({len(attachments)}) ===')
        for record in attachments:
            print(f"  {record['a.attachment_id']}: {record['a.attachment_name']}")
            print(f"    Policy: {record['a.policy_id']}, Type: {record['a.data_type']}, Rows: {record['a.row_count']}")
        
        if not attachments:
            print("  No attachments found in Neo4j")
        
        # Check HAS_ATTACHMENT relationships
        result2 = session.run('MATCH (p:Policy)-[r:HAS_ATTACHMENT]->(a:Attachment) RETURN p.policy_id, a.attachment_name LIMIT 20')
        rels = list(result2)
        print(f'\n=== HAS_ATTACHMENT RELATIONSHIPS ({len(rels)}) ===')
        for record in rels:
            print(f"  Policy {record['p.policy_id']} -> {record['a.attachment_name']}")
        
        if not rels:
            print("  No HAS_ATTACHMENT relationships found")
        
        # Check policies
        result3 = session.run('MATCH (p:Policy) RETURN p.policy_id, p.policy_name LIMIT 20')
        policies = list(result3)
        print(f'\n=== POLICIES IN NEO4J ({len(policies)}) ===')
        for record in policies:
            print(f"  {record['p.policy_id']}: {record['p.policy_name']}")
        
        # Check denial rules count
        result4 = session.run('MATCH (dr:DenialRule) RETURN count(dr) as count')
        dr_count = result4.single()['count']
        print(f'\n=== DENIAL RULES: {dr_count} ===')
        
        # Check tactics count
        result5 = session.run('MATCH (t:Tactic) RETURN count(t) as count')
        t_count = result5.single()['count']
        print(f'=== TACTICS: {t_count} ===')
        
    tool.close()
else:
    print("Could not connect to Neo4j")
