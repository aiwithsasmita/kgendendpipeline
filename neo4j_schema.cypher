// ============================================================================
// NEO4J SCHEMA FOR HEALTHCARE DENIAL RULES & FRAUD DETECTION SYSTEM
// ============================================================================
// This schema models policies, denial rules, tactics, codes, and fraud patterns
// for healthcare claims processing and fraud detection.
// ============================================================================

// ============================================================================
// CONSTRAINTS & INDEXES
// ============================================================================

// Core Entity Constraints
CREATE CONSTRAINT policy_id IF NOT EXISTS FOR (p:Policy) REQUIRE p.policy_id IS UNIQUE;
CREATE CONSTRAINT denial_rule_id IF NOT EXISTS FOR (dr:DenialRule) REQUIRE dr.rule_id IS UNIQUE;
CREATE CONSTRAINT tactic_id IF NOT EXISTS FOR (t:Tactic) REQUIRE t.tactic_id IS UNIQUE;
CREATE CONSTRAINT cpt_code IF NOT EXISTS FOR (c:CPTCode) REQUIRE c.code IS UNIQUE;
CREATE CONSTRAINT hcpcs_code IF NOT EXISTS FOR (h:HCPCSCode) REQUIRE h.code IS UNIQUE;
CREATE CONSTRAINT modifier_code IF NOT EXISTS FOR (m:Modifier) REQUIRE m.code IS UNIQUE;
CREATE CONSTRAINT drg_code IF NOT EXISTS FOR (d:DRGCode) REQUIRE d.code IS UNIQUE;
CREATE CONSTRAINT fraud_provider_id IF NOT EXISTS FOR (fp:FraudulentProvider) REQUIRE fp.provider_id IS UNIQUE;
CREATE CONSTRAINT fraud_member_id IF NOT EXISTS FOR (fm:FraudulentMember) REQUIRE fm.member_id IS UNIQUE;

// Performance Indexes
CREATE INDEX policy_name_idx IF NOT EXISTS FOR (p:Policy) ON (p.policy_name);
CREATE INDEX denial_rule_type_idx IF NOT EXISTS FOR (dr:DenialRule) ON (dr.rule_type);
CREATE INDEX tactic_category_idx IF NOT EXISTS FOR (t:Tactic) ON (t.category);
CREATE INDEX fraud_detection_date_idx IF NOT EXISTS FOR (fp:FraudulentProvider) ON (fp.detection_date);
CREATE INDEX fraud_member_date_idx IF NOT EXISTS FOR (fm:FraudulentMember) ON (fm.detection_date);

// ============================================================================
// NODE LABELS & PROPERTIES
// ============================================================================

// ----------------------------------------------------------------------------
// POLICY NODE
// ----------------------------------------------------------------------------
// Represents insurance policies with extracted text and metadata
// Properties:
//   - policy_id: Unique identifier (REQUIRED)
//   - policy_name: Name of the policy
//   - policy_type: Type (e.g., "Medical", "Pharmacy", "Behavioral Health")
//   - version: Policy version number
//   - effective_date: When policy becomes effective
//   - expiration_date: When policy expires
//   - extracted_text: Full extracted text from policy document
//   - summary: Brief summary of policy
//   - coverage_type: Type of coverage
//   - issuer: Organization that issued the policy
//   - created_at: Timestamp
//   - updated_at: Timestamp
// Example:
// CREATE (p:Policy {
//   policy_id: "POL-2024-001",
//   policy_name: "Prior Authorization Requirements",
//   policy_type: "Medical",
//   version: "1.2",
//   effective_date: date("2024-01-01"),
//   extracted_text: "Full policy text here...",
//   summary: "Requires prior auth for high-cost procedures"
// })

// ----------------------------------------------------------------------------
// DENIAL RULE NODE
// ----------------------------------------------------------------------------
// Represents specific denial rules with detection logic
// Properties:
//   - rule_id: Unique identifier (REQUIRED)
//   - rule_name: Name of the rule
//   - rule_description: Detailed description
//   - rule_type: Type (e.g., "Medical Necessity", "Coding", "Authorization")
//   - condition: Condition that triggers the rule (text)
//   - detection_logic: Logical expression for detection (e.g., SQL-like, JSON)
//   - denial_reason_code: Standard denial reason code
//   - simulated_example: Example scenario demonstrating the rule
//   - active: Boolean - if rule is currently active
//   - created_at: Timestamp
//   - updated_at: Timestamp
// Example:
// CREATE (dr:DenialRule {
//   rule_id: "DR-001",
//   rule_name: "Duplicate Claim Check",
//   rule_description: "Denies duplicate claims submitted within 30 days",
//   rule_type: "Coding",
//   condition: "Same CPT code, same provider, same member within 30 days",
//   detection_logic: "SELECT * WHERE cpt_code = prev_cpt AND days_diff <= 30",
//   simulated_example: "Claim A: CPT 99213 on 1/1/2024, Claim B: CPT 99213 on 1/15/2024 -> DENY"
// })

// ----------------------------------------------------------------------------
// TACTIC NODE
// ----------------------------------------------------------------------------
// Represents tactics for handling denials or fraud patterns
// Same structure as DenialRule for consistency
// Properties:
//   - tactic_id: Unique identifier (REQUIRED)
//   - tactic_name: Name of the tactic
//   - tactic_description: Detailed description
//   - tactic_type: Type (e.g., "Prevention", "Detection", "Mitigation", "Appeal", "Recovery")
//   - condition: Condition when tactic applies (text)
//   - detection_logic: Logical expression for detection (e.g., SQL-like, JSON)
//   - tactic_reason_code: Standard tactic reason code
//   - simulated_example: Example scenario demonstrating the tactic
//   - cost_impact: Estimated cost impact
//   - action_steps: Steps to execute (array or JSON)
//   - active: Boolean - if tactic is currently active
//   - created_at: Timestamp
//   - updated_at: Timestamp
// Example:
// CREATE (t:Tactic {
//   tactic_id: "TAC-001",
//   tactic_name: "Appeal Strategy for Prior Auth Denials",
//   tactic_description: "Standard appeal process for prior authorization denials",
//   tactic_type: "Appeal",
//   condition: "Prior authorization denied due to missing documentation",
//   detection_logic: "denial_reason = 'PA001' AND documentation_complete = false",
//   tactic_reason_code: "TAC-PA-001",
//   simulated_example: "PA denied for MRI - gather physician notes showing medical necessity, resubmit within 30 days, appeal approved",
//   cost_impact: 5000.00,
//   action_steps: ["Review denial reason", "Gather supporting documentation", "Submit appeal within 30 days", "Follow up weekly"],
//   active: true,
//   created_at: datetime()
// })

// ----------------------------------------------------------------------------
// CPT CODE NODE
// ----------------------------------------------------------------------------
// Current Procedural Terminology codes
// Properties:
//   - code: CPT code (REQUIRED, e.g., "99213")
//   - description: Full description
//   - relative_value_units: RVU value
//   - effective_date: When code became effective
//   - termination_date: When code was terminated (if applicable)
// Example:
// CREATE (c:CPTCode {
//   code: "99213",
//   description: "Office/Outpatient Visit, Established Patient, Level 3",
//   relative_value_units: 1.3
// })

// ----------------------------------------------------------------------------
// HCPCS CODE NODE
// ----------------------------------------------------------------------------
// Healthcare Common Procedure Coding System codes
// Properties:
//   - code: HCPCS code (REQUIRED, e.g., "J1234")
//   - description: Full description
//   - level: Level (1 or 2)
//   - effective_date: When code became effective
// Example:
// CREATE (h:HCPCSCode {
//   code: "E0470",
//   description: "Respiratory assist device, bilevel pressure capability",
//   level: 2
// })

// ----------------------------------------------------------------------------
// MODIFIER NODE
// ----------------------------------------------------------------------------
// Procedure modifiers
// Properties:
//   - code: Modifier code (REQUIRED, e.g., "25", "59")
//   - description: Description
//   - usage_notes: Notes on proper usage
// Example:
// CREATE (m:Modifier {
//   code: "25",
//   description: "Significant, Separately Identifiable E&M Service"
// })

// ----------------------------------------------------------------------------
// DRG CODE NODE
// ----------------------------------------------------------------------------
// Diagnosis Related Group codes
// Properties:
//   - code: DRG code (REQUIRED, e.g., "470")
//   - description: Full description
//   - weight: DRG weight
// Example:
// CREATE (d:DRGCode {
//   code: "470",
//   description: "Major Joint Replacement",
//   weight: 1.8974
// })

// ----------------------------------------------------------------------------
// OTHER CODE NODE (Generic)
// ----------------------------------------------------------------------------
// For ICD-10, Revenue codes, Place of Service, etc.
// Properties:
//   - code: Code value (REQUIRED)
//   - code_type: Type (e.g., "ICD10", "Revenue", "POS")
//   - description: Description
//   - effective_date: Effective date
// Example:
// CREATE (oc:OtherCode {
//   code: "E11.9",
//   code_type: "ICD10",
//   description: "Type 2 diabetes mellitus without complications"
// })

// ----------------------------------------------------------------------------
// EXCLUSION NODE
// ----------------------------------------------------------------------------
// Represents exclusions in policies
// Properties:
//   - exclusion_id: Unique identifier
//   - exclusion_type: Type (e.g., "Service", "Provider", "Diagnosis")
//   - description: What is excluded
//   - reason: Reason for exclusion
//   - effective_date: When exclusion starts
//   - expiration_date: When exclusion ends
// Example:
// CREATE (e:Exclusion {
//   exclusion_id: "EXC-001",
//   exclusion_type: "Service",
//   description: "Cosmetic procedures not medically necessary",
//   reason: "Not covered under plan"
// })

// ----------------------------------------------------------------------------
// EXTERNAL LINK NODE
// ----------------------------------------------------------------------------
// External references (guidelines, regulations, websites)
// Properties:
//   - link_id: Unique identifier
//   - url: URL
//   - title: Title of the resource
//   - source: Source (e.g., "CMS", "AMA", "FDA")
//   - link_type: Type (e.g., "Guideline", "Regulation", "Documentation")
//   - description: Description
//   - last_verified: Last time link was verified
// Example:
// CREATE (el:ExternalLink {
//   link_id: "LINK-001",
//   url: "https://www.cms.gov/Medicare/Coding/...",
//   title: "CMS Coding Guidelines 2024",
//   source: "CMS",
//   link_type: "Guideline"
// })

// ----------------------------------------------------------------------------
// COMPETITOR ANALYSIS NODE
// ----------------------------------------------------------------------------
// Competitor analysis reports
// Properties:
//   - report_id: Unique identifier
//   - competitor_name: Name of competitor
//   - report_date: Date of analysis
//   - summary: Summary of findings
//   - denial_rate: Competitor's denial rate
//   - approval_rate: Competitor's approval rate
//   - average_processing_time: Time in days
//   - key_differentiators: What sets them apart
//   - strengths: List of strengths
//   - weaknesses: List of weaknesses
//   - market_share: Market share percentage
//   - report_text: Full report text
// Example:
// CREATE (ca:CompetitorAnalysis {
//   report_id: "CA-2024-Q1",
//   competitor_name: "Competitor Health Plans Inc",
//   report_date: date("2024-03-31"),
//   denial_rate: 0.12,
//   summary: "Competitor has lower denial rate but slower processing"
// })

// ----------------------------------------------------------------------------
// FRAUDULENT PROVIDER NODE
// ----------------------------------------------------------------------------
// Providers identified as fraudulent
// Properties:
//   - provider_id: Unique provider identifier (REQUIRED)
//   - provider_name: Name of provider
//   - npi: National Provider Identifier
//   - specialty: Provider specialty
//   - detection_date: When fraud was detected
//   - fraud_type: Type of fraud (e.g., "Upcoding", "Unbundling", "Phantom Billing")
//   - fraud_behavior: Description of fraudulent behavior
//   - total_impact: Total financial impact
//   - claim_count: Number of fraudulent claims
//   - investigation_status: Status (e.g., "Under Investigation", "Confirmed", "Resolved")
//   - reported_to_authorities: Boolean
//   - sanctions: Any sanctions applied
//   - risk_score: Risk score (0-100)
//   - first_incident_date: Date of first incident
//   - last_incident_date: Date of last incident
//   - notes: Additional notes
// Example:
// CREATE (fp:FraudulentProvider {
//   provider_id: "PROV-12345",
//   provider_name: "ABC Medical Clinic",
//   npi: "1234567890",
//   detection_date: date("2024-01-15"),
//   fraud_type: "Upcoding",
//   fraud_behavior: "Consistently billing level 5 E&M visits for routine care",
//   total_impact: 250000.00,
//   claim_count: 450,
//   investigation_status: "Under Investigation",
//   risk_score: 85
// })

// ----------------------------------------------------------------------------
// FRAUDULENT MEMBER NODE
// ----------------------------------------------------------------------------
// Members identified as fraudulent
// Properties:
//   - member_id: Unique member identifier (REQUIRED)
//   - member_name: Name of member
//   - detection_date: When fraud was detected
//   - fraud_type: Type of fraud (e.g., "Identity Theft", "Card Sharing", "Prescription Fraud")
//   - fraud_behavior: Description of fraudulent behavior
//   - total_impact: Total financial impact
//   - claim_count: Number of fraudulent claims
//   - investigation_status: Status
//   - reported_to_authorities: Boolean
//   - sanctions: Any sanctions applied
//   - risk_score: Risk score (0-100)
//   - first_incident_date: Date of first incident
//   - last_incident_date: Date of last incident
//   - notes: Additional notes
// Example:
// CREATE (fm:FraudulentMember {
//   member_id: "MEM-67890",
//   detection_date: date("2024-02-10"),
//   fraud_type: "Card Sharing",
//   fraud_behavior: "Member card used simultaneously in different states",
//   total_impact: 15000.00,
//   claim_count: 25,
//   investigation_status: "Confirmed",
//   risk_score: 92
// })

// ============================================================================
// RELATIONSHIPS
// ============================================================================

// ----------------------------------------------------------------------------
// Policy Relationships
// ----------------------------------------------------------------------------
// Policy contains Denial Rules
// (:Policy)-[:CONTAINS_RULE]->(:DenialRule)

// Policy contains Tactics
// (:Policy)-[:CONTAINS_TACTIC]->(:Tactic)

// Policy has Exclusions
// (:Policy)-[:HAS_EXCLUSION]->(:Exclusion)

// Policy references External Links
// (:Policy)-[:REFERENCES]->(:ExternalLink)

// Policy compared with Competitor Analysis
// (:Policy)-[:COMPARED_WITH]->(:CompetitorAnalysis)

// Policy supersedes previous Policy
// (:Policy)-[:SUPERSEDES]->(:Policy)

// ----------------------------------------------------------------------------
// Denial Rule Relationships
// ----------------------------------------------------------------------------
// Denial Rule applies to CPT codes
// (:DenialRule)-[:APPLIES_TO_CPT]->(:CPTCode)

// Denial Rule applies to HCPCS codes
// (:DenialRule)-[:APPLIES_TO_HCPCS]->(:HCPCSCode)

// Denial Rule applies to DRG codes
// (:DenialRule)-[:APPLIES_TO_DRG]->(:DRGCode)

// Denial Rule applies to Other codes
// (:DenialRule)-[:APPLIES_TO_CODE]->(:OtherCode)

// Denial Rule requires Modifiers
// (:DenialRule)-[:REQUIRES_MODIFIER]->(:Modifier)

// Denial Rule references External Links
// (:DenialRule)-[:REFERENCES]->(:ExternalLink)

// Denial Rule triggers Tactic
// (:DenialRule)-[:TRIGGERS_TACTIC]->(:Tactic)

// Denial Rule depends on another Denial Rule
// (:DenialRule)-[:DEPENDS_ON]->(:DenialRule)

// Denial Rule detected by Fraudulent Provider pattern
// (:DenialRule)-[:DETECTS_FRAUD]->(:FraudulentProvider)

// Denial Rule detected by Fraudulent Member pattern
// (:DenialRule)-[:DETECTS_FRAUD]->(:FraudulentMember)

// ----------------------------------------------------------------------------
// Tactic Relationships (Same as DenialRule for consistency)
// ----------------------------------------------------------------------------
// Tactic applies to CPT codes
// (:Tactic)-[:APPLIES_TO_CPT]->(:CPTCode)

// Tactic applies to HCPCS codes
// (:Tactic)-[:APPLIES_TO_HCPCS]->(:HCPCSCode)

// Tactic applies to DRG codes
// (:Tactic)-[:APPLIES_TO_DRG]->(:DRGCode)

// Tactic applies to Other codes
// (:Tactic)-[:APPLIES_TO_CODE]->(:OtherCode)

// Tactic requires Modifiers
// (:Tactic)-[:REQUIRES_MODIFIER]->(:Modifier)

// Tactic references External Links
// (:Tactic)-[:REFERENCES]->(:ExternalLink)

// Tactic depends on another Tactic
// (:Tactic)-[:DEPENDS_ON]->(:Tactic)

// Tactic detected by Fraudulent Provider pattern
// (:Tactic)-[:DETECTS_FRAUD]->(:FraudulentProvider)

// Tactic detected by Fraudulent Member pattern
// (:Tactic)-[:DETECTS_FRAUD]->(:FraudulentMember)

// Tactic is alternative to another Tactic
// (:Tactic)-[:ALTERNATIVE_TO]->(:Tactic)

// Tactic follows another Tactic (workflow)
// (:Tactic)-[:FOLLOWED_BY]->(:Tactic)

// ----------------------------------------------------------------------------
// Code Relationships
// ----------------------------------------------------------------------------
// CPT bundled with another CPT
// (:CPTCode)-[:BUNDLED_WITH]->(:CPTCode)

// CPT requires Modifier
// (:CPTCode)-[:REQUIRES_MODIFIER]->(:Modifier)

// HCPCS requires Modifier
// (:HCPCSCode)-[:REQUIRES_MODIFIER]->(:Modifier)

// CPT maps to DRG
// (:CPTCode)-[:MAPS_TO_DRG]->(:DRGCode)

// OtherCode (ICD10) maps to DRG
// (:OtherCode)-[:MAPS_TO_DRG]->(:DRGCode)

// CPT replaced by another CPT
// (:CPTCode)-[:REPLACED_BY]->(:CPTCode)

// HCPCS replaced by another HCPCS
// (:HCPCSCode)-[:REPLACED_BY]->(:HCPCSCode)

// ----------------------------------------------------------------------------
// Fraud Relationships
// ----------------------------------------------------------------------------
// Fraudulent Provider committed fraud with CPT codes
// (:FraudulentProvider)-[:FRAUD_WITH_CPT {frequency: INT, total_amount: FLOAT}]->(:CPTCode)

// Fraudulent Provider committed fraud with HCPCS codes
// (:FraudulentProvider)-[:FRAUD_WITH_HCPCS {frequency: INT, total_amount: FLOAT}]->(:HCPCSCode)

// Fraudulent Provider violated Denial Rule
// (:FraudulentProvider)-[:VIOLATED_RULE {violation_count: INT, date: DATE}]->(:DenialRule)

// Fraudulent Member committed fraud with CPT codes
// (:FraudulentMember)-[:FRAUD_WITH_CPT {frequency: INT, total_amount: FLOAT}]->(:CPTCode)

// Fraudulent Provider associated with Fraudulent Member
// (:FraudulentProvider)-[:ASSOCIATED_WITH {claim_count: INT, total_amount: FLOAT}]->(:FraudulentMember)

// Fraudulent Provider pattern similar to another
// (:FraudulentProvider)-[:SIMILAR_PATTERN {similarity_score: FLOAT}]->(:FraudulentProvider)

// Fraudulent Member pattern similar to another
// (:FraudulentMember)-[:SIMILAR_PATTERN {similarity_score: FLOAT}]->(:FraudulentMember)

// ----------------------------------------------------------------------------
// Exclusion Relationships
// ----------------------------------------------------------------------------
// Exclusion applies to CPT codes
// (:Exclusion)-[:EXCLUDES_CPT]->(:CPTCode)

// Exclusion applies to HCPCS codes
// (:Exclusion)-[:EXCLUDES_HCPCS]->(:HCPCSCode)

// Exclusion applies to Other codes
// (:Exclusion)-[:EXCLUDES_CODE]->(:OtherCode)

// ============================================================================
// EXAMPLE DATA CREATION QUERIES
// ============================================================================

// Example 1: Create a Policy with Denial Rule and related codes
/*
CREATE (p:Policy {
  policy_id: "POL-2024-001",
  policy_name: "Medical Necessity Guidelines",
  policy_type: "Medical",
  version: "2.1",
  effective_date: date("2024-01-01"),
  extracted_text: "This policy establishes medical necessity criteria...",
  summary: "Defines when services are medically necessary",
  created_at: datetime()
})

CREATE (dr:DenialRule {
  rule_id: "DR-001",
  rule_name: "Duplicate Service Check",
  rule_description: "Prevents duplicate billing for same service",
  rule_type: "Coding",
  condition: "Same CPT, same date, same provider, same member",
  detection_logic: "SELECT COUNT(*) FROM claims WHERE cpt = ? AND date = ? AND provider = ? AND member = ? HAVING COUNT(*) > 1",
  denial_reason_code: "DUP-001",
  simulated_example: "Provider bills CPT 99213 twice on same day for same patient - second claim denied",
  active: true,
  created_at: datetime()
})

CREATE (cpt:CPTCode {
  code: "99213",
  description: "Office outpatient visit 15 minutes",
  relative_value_units: 1.3
})

CREATE (p)-[:CONTAINS_RULE]->(dr)
CREATE (dr)-[:APPLIES_TO_CPT]->(cpt)
*/

// Example 2: Create Fraudulent Provider with patterns
/*
CREATE (fp:FraudulentProvider {
  provider_id: "PROV-99999",
  provider_name: "Suspicious Medical Group",
  npi: "9876543210",
  specialty: "Internal Medicine",
  detection_date: date("2024-03-15"),
  fraud_type: "Upcoding",
  fraud_behavior: "Bills 95% of all E&M visits as level 5 (99215) regardless of complexity",
  total_impact: 500000.00,
  claim_count: 1200,
  investigation_status: "Under Investigation",
  risk_score: 95,
  first_incident_date: date("2023-01-01"),
  last_incident_date: date("2024-03-10")
})

CREATE (cpt_high:CPTCode {
  code: "99215",
  description: "Office outpatient visit 40 minutes"
})

CREATE (dr_upcoding:DenialRule {
  rule_id: "DR-FRAUD-001",
  rule_name: "E&M Upcoding Detection",
  rule_description: "Detects abnormal patterns of high-level E&M billing",
  rule_type: "Fraud Detection",
  condition: "Provider bills >80% of E&M visits as level 4 or 5",
  detection_logic: "SELECT provider_id, COUNT(*) as total, SUM(CASE WHEN cpt IN ('99214','99215') THEN 1 ELSE 0 END) as high_level FROM claims GROUP BY provider_id HAVING (high_level/total) > 0.8",
  active: true,
  created_at: datetime()
})

CREATE (fp)-[:FRAUD_WITH_CPT {frequency: 1140, total_amount: 480000.00}]->(cpt_high)
CREATE (dr_upcoding)-[:DETECTS_FRAUD]->(fp)
*/

// Example 3: Create Tactic with workflow (same structure as DenialRule)
/*
CREATE (t1:Tactic {
  tactic_id: "TAC-001",
  tactic_name: "Prior Auth Appeal Process",
  tactic_description: "Standard appeal process for prior authorization denials",
  tactic_type: "Appeal",
  condition: "Prior authorization denied due to missing documentation or insufficient medical necessity",
  detection_logic: "SELECT * FROM denials WHERE denial_reason LIKE 'PA%' AND appeal_eligible = true",
  tactic_reason_code: "TAC-PA-001",
  simulated_example: "Claim: MRI Lumbar Spine (CPT 72148) denied for PA. Action: Gathered physician notes documenting chronic back pain, failed conservative treatment. Resubmitted appeal with clinical documentation. Result: Appeal approved within 10 days.",
  cost_impact: 3500.00,
  action_steps: ["Review denial reason", "Gather supporting documentation", "Submit appeal within 30 days", "Follow up weekly"],
  active: true,
  created_at: datetime(),
  updated_at: datetime()
})

CREATE (t2:Tactic {
  tactic_id: "TAC-002",
  tactic_name: "Peer-to-Peer Review",
  tactic_description: "Request peer-to-peer review with medical director when initial appeal fails",
  tactic_type: "Appeal",
  condition: "Initial appeal denied but clinical documentation supports medical necessity",
  detection_logic: "SELECT * FROM appeals WHERE appeal_status = 'Denied' AND appeal_count = 1 AND clinical_score > 0.7",
  tactic_reason_code: "TAC-P2P-001",
  simulated_example: "Claim: Knee Replacement (CPT 27447) appeal denied. Action: Requested P2P with medical director, presented X-rays showing bone-on-bone arthritis, documented failed physical therapy. Result: Overturned, surgery approved.",
  cost_impact: 25000.00,
  action_steps: ["Request P2P within 5 days", "Prepare clinical summary", "Schedule call with attending physician", "Document outcome thoroughly"],
  active: true,
  created_at: datetime(),
  updated_at: datetime()
})

CREATE (cpt_mri:CPTCode {code: "72148", description: "MRI Lumbar Spine without contrast"})
CREATE (cpt_knee:CPTCode {code: "27447", description: "Total Knee Arthroplasty"})

CREATE (t1)-[:APPLIES_TO_CPT]->(cpt_mri)
CREATE (t2)-[:APPLIES_TO_CPT]->(cpt_knee)
CREATE (t1)-[:FOLLOWED_BY]->(t2)
CREATE (t1)-[:DEPENDS_ON]->(t2)
*/

// ============================================================================
// USEFUL QUERY PATTERNS
// ============================================================================

// Find all denial rules for a specific CPT code
/*
MATCH (cpt:CPTCode {code: '99213'})<-[:APPLIES_TO_CPT]-(dr:DenialRule)
RETURN dr.rule_id, dr.rule_name, dr.rule_description
*/

// Find all fraudulent providers using specific CPT codes
/*
MATCH (fp:FraudulentProvider)-[r:FRAUD_WITH_CPT]->(cpt:CPTCode {code: '99215'})
RETURN fp.provider_name, fp.fraud_type, r.frequency, r.total_amount, fp.risk_score
ORDER BY r.total_amount DESC
*/

// Find denial rules that detect specific fraud patterns
/*
MATCH (dr:DenialRule)-[:DETECTS_FRAUD]->(fp:FraudulentProvider)
WHERE fp.fraud_type = 'Upcoding'
RETURN dr.rule_id, dr.rule_name, COUNT(fp) as providers_detected
ORDER BY providers_detected DESC
*/

// Find tactics triggered by specific denial rules
/*
MATCH (dr:DenialRule {rule_id: 'DR-001'})-[:TRIGGERS_TACTIC]->(t:Tactic)
RETURN t.tactic_name, t.tactic_type, t.cost_impact
*/

// Find all codes excluded by a policy
/*
MATCH (p:Policy {policy_id: 'POL-2024-001'})-[:HAS_EXCLUSION]->(e:Exclusion)
MATCH (e)-[:EXCLUDES_CPT|EXCLUDES_HCPCS|EXCLUDES_CODE]->(code)
RETURN e.exclusion_type, e.description, labels(code)[0] as code_type, 
       code.code as code, code.description as code_description
*/

// Find similar fraud patterns across providers
/*
MATCH (fp1:FraudulentProvider)-[s:SIMILAR_PATTERN]->(fp2:FraudulentProvider)
WHERE s.similarity_score > 0.8
RETURN fp1.provider_name, fp2.provider_name, fp1.fraud_type, 
       s.similarity_score, fp1.total_impact + fp2.total_impact as combined_impact
ORDER BY combined_impact DESC
*/

// Find policies and their competitor analysis
/*
MATCH (p:Policy)-[:COMPARED_WITH]->(ca:CompetitorAnalysis)
RETURN p.policy_name, ca.competitor_name, ca.denial_rate, 
       ca.approval_rate, ca.key_differentiators
*/

// Find chain of tactics (workflow)
/*
MATCH path = (t1:Tactic)-[:FOLLOWED_BY*]->(t2:Tactic)
WHERE t1.tactic_id = 'TAC-001'
RETURN [node in nodes(path) | node.tactic_name] as tactic_workflow
*/

// Find providers and members associated in fraud
/*
MATCH (fp:FraudulentProvider)-[r:ASSOCIATED_WITH]->(fm:FraudulentMember)
RETURN fp.provider_name, fm.member_id, r.claim_count, r.total_amount,
       fp.fraud_type as provider_fraud, fm.fraud_type as member_fraud
ORDER BY r.total_amount DESC
*/

// Find all denial rules with their dependencies
/*
MATCH (dr1:DenialRule)-[:DEPENDS_ON]->(dr2:DenialRule)
RETURN dr1.rule_name as dependent_rule, dr2.rule_name as depends_on_rule,
       dr1.condition, dr2.condition
*/

// ============================================================================
// MATERIALIZED VIEWS / SUMMARY QUERIES
// ============================================================================

// Fraud Impact Summary by Type
/*
MATCH (fp:FraudulentProvider)
WITH fp.fraud_type as fraud_type, 
     COUNT(fp) as provider_count,
     SUM(fp.total_impact) as total_financial_impact,
     AVG(fp.risk_score) as avg_risk_score
RETURN fraud_type, provider_count, total_financial_impact, avg_risk_score
ORDER BY total_financial_impact DESC
*/

// Denial Rule Effectiveness
/*
MATCH (dr:DenialRule)-[:DETECTS_FRAUD]->(f)
WITH dr, COUNT(f) as fraud_cases_detected
RETURN dr.rule_id, dr.rule_name, dr.rule_type, fraud_cases_detected
ORDER BY fraud_cases_detected DESC
*/

// Most Common Fraud Code Combinations
/*
MATCH (fp:FraudulentProvider)-[:FRAUD_WITH_CPT]->(cpt:CPTCode)
WITH cpt, COUNT(DISTINCT fp) as provider_count, SUM(fp.total_impact) as impact
RETURN cpt.code, cpt.description, provider_count, impact
ORDER BY provider_count DESC
LIMIT 10
*/

// Tactic Analysis
/*
MATCH (t:Tactic)
OPTIONAL MATCH (t)<-[:TRIGGERS_TACTIC]-(dr:DenialRule)
WITH t, COUNT(dr) as triggered_by_rules
RETURN t.tactic_name, t.tactic_type, t.cost_impact, triggered_by_rules
ORDER BY t.cost_impact DESC
*/

// ============================================================================
// END OF SCHEMA
// ============================================================================
