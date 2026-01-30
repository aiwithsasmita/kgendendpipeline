# Advanced Practice Health Care Provider Policy - Denial Rules & Fraud Tactics

**Policy Number:** 2025R5009A  
**Generated:** 2026-01-30 13:32  

---

## Policy Summary

UnitedHealthcare policy governing reimbursement for Advanced Practice Health Care Providers (PA, NP, CNS) including eligibility requirements, NPI billing rules, scope of practice limitations, and 85% fee schedule reimbursement rates.

---

## Code Reference Tables

### Inline Codes (from policy text)
| Code | Type |
|------|------|
| 99213 | CPT |
| 99214 | CPT |
| 99215 | CPT |
| All CPT codes | Code |
| Complex E&M codes | Code |
| Complex procedure codes | Code |
| Consultation codes | Code |
| E&M codes | Code |
| E&M codes with telehealth modifiers | Code |
| Emergency codes | Code |
| Procedure codes | Code |
| Procedure codes requiring supervision | Code |
| Specialty procedure codes | Code |
| Surgical codes | Code |
| Telehealth codes | Code |
| Urgent care codes | Code |


---

## DENIAL RULES

### CRITICAL SEVERITY - Must Implement
*These rules are explicitly stated as denial triggers in the policy text.*

---

### RULE APHCP-001: Non-Physician Provider Direct Billing Prohibition
**Severity:** 🔴 CRITICAL

**1. Denial Code Description:**  
`APHCP-NPP-DIRECT` - Claims submitted directly by nonphysician providers (nurses, medical assistants) under their own NPI are denied. Nonphysician providers cannot bill directly and must bill incident-to a supervising provider.

**2. CPT/HCPCS Codes Required:**
| Codes | Source |
|-------|--------|
| All CPT codes | Inline (policy text) |

**3. Modifiers:**  
No modifiers can override this restriction

**4. Other Codes/ICD:**  
N/A

**5. Denial Conditions:**
- NONPHYSICIAN_PROVIDER_NPI
- DIRECT_BILLING

**6. Detection Logic:**  
IF provider_type = 'Nonphysician Provider' AND billing_npi = provider_own_npi THEN DENY

**7. Simulated Claims:**

| Claim | DOS | Code | Result |
|-------|-----|------|--------|
| CLM-001 | 2025-01-15 | 99213 | **PAID** |
| CLM-002 | 2025-01-15 | 99213 | **DENIED: APHCP-NPP-DIRECT** |

---

### RULE APHCP-002: Advanced Practice Provider Without NPI
**Severity:** 🔴 CRITICAL

**1. Denial Code Description:**  
`APHCP-NO-NPI` - Claims from Advanced Practice Health Care Providers who do not have their own NPI number are denied when attempting to bill directly.

**2. CPT/HCPCS Codes Required:**
| Codes | Source |
|-------|--------|
| All CPT codes | Inline (policy text) |

**3. Modifiers:**  
N/A

**4. Other Codes/ICD:**  
N/A

**5. Denial Conditions:**
- APHCP_PROVIDER
- NO_NPI
- DIRECT_BILLING

**6. Detection Logic:**  
IF provider_type IN ('PA', 'NP', 'CNS') AND has_npi = FALSE AND billing_method = 'DIRECT' THEN DENY

**7. Simulated Claims:**

| Claim | DOS | Code | Result |
|-------|-----|------|--------|
| CLM-001 | 2025-01-15 | 99213 | **PAID** |
| CLM-002 | 2025-01-15 | 99213 | **DENIED: APHCP-NO-NPI** |

---

### RULE APHCP-003: Out of Scope Practice
**Severity:** 🔴 CRITICAL

**1. Denial Code Description:**  
`APHCP-SCOPE` - Services performed by Advanced Practice Health Care Providers outside their scope of licensure or certification are denied.

**2. CPT/HCPCS Codes Required:**
| Codes | Source |
|-------|--------|
| All CPT codes | Inline (policy text) |

**3. Modifiers:**  
N/A

**4. Other Codes/ICD:**  
N/A

**5. Denial Conditions:**
- APHCP_PROVIDER
- OUT_OF_SCOPE

**6. Detection Logic:**  
IF provider_type IN ('PA', 'NP', 'CNS') AND service_code NOT IN provider_scope_codes THEN DENY

**7. Simulated Claims:**

| Claim | DOS | Code | Result |
|-------|-----|------|--------|
| CLM-001 | 2025-01-15 | 99213 | **PAID** |
| CLM-002 | 2025-01-15 | 33510 | **DENIED: APHCP-SCOPE** |

---

### RULE APHCP-004: Non-Physician Service Requirement
**Severity:** 🔴 CRITICAL

**1. Denial Code Description:**  
`APHCP-NON-PHYS-SVC` - Services that are not traditionally considered physician services when performed by Advanced Practice Health Care Providers are denied.

**2. CPT/HCPCS Codes Required:**
| Codes | Source |
|-------|--------|
| All CPT codes | Inline (policy text) |

**3. Modifiers:**  
N/A

**4. Other Codes/ICD:**  
N/A

**5. Denial Conditions:**
- APHCP_PROVIDER
- NON_PHYSICIAN_SERVICE

**6. Detection Logic:**  
IF provider_type IN ('PA', 'NP', 'CNS') AND service_code NOT IN traditional_physician_services THEN DENY

**7. Simulated Claims:**

| Claim | DOS | Code | Result |
|-------|-----|------|--------|
| CLM-001 | 2025-01-15 | 99213 | **PAID** |
| CLM-002 | 2025-01-15 | 97110 | **DENIED: APHCP-NON-PHYS-SVC** |

---

### RULE APHCP-005: Unlicensed State Practice
**Severity:** 🔴 CRITICAL

**1. Denial Code Description:**  
`APHCP-UNLICENSED` - Services performed by Advanced Practice Health Care Providers in states where they are not licensed are denied.

**2. CPT/HCPCS Codes Required:**
| Codes | Source |
|-------|--------|
| All CPT codes | Inline (policy text) |

**3. Modifiers:**  
N/A

**4. Other Codes/ICD:**  
N/A

**5. Denial Conditions:**
- APHCP_PROVIDER
- UNLICENSED_STATE

**6. Detection Logic:**  
IF provider_type IN ('PA', 'NP', 'CNS') AND service_state NOT IN provider_licensed_states THEN DENY

**7. Simulated Claims:**

| Claim | DOS | Code | Result |
|-------|-----|------|--------|
| CLM-001 | 2025-01-15 | XXXXX | **PAID** |
| CLM-002 | 2025-01-15 | XXXXX | **DENIED: APHCP-UNLICENSED** |

---

### RULE APHCP-006: Non-Covered Service
**Severity:** 🔴 CRITICAL

**1. Denial Code Description:**  
`APHCP-NOT-COVERED` - Services that are not covered under the member's benefit plan are denied regardless of provider type.

**2. CPT/HCPCS Codes Required:**
| Codes | Source |
|-------|--------|
| All CPT codes | Inline (policy text) |

**3. Modifiers:**  
N/A

**4. Other Codes/ICD:**  
N/A

**5. Denial Conditions:**
- NOT_COVERED_SERVICE

**6. Detection Logic:**  
IF service_code NOT IN member_covered_services THEN DENY

**7. Simulated Claims:**

| Claim | DOS | Code | Result |
|-------|-----|------|--------|
| CLM-001 | 2025-01-15 | 99213 | **PAID** |
| CLM-002 | 2025-01-15 | 19318 | **DENIED: APHCP-NOT-COVERED** |

---

### RULE APHCP-008: Invalid Supervising Provider
**Severity:** 🔴 CRITICAL

**1. Denial Code Description:**  
`APHCP-INVALID-SUPER` - Claims billed incident-to a supervising provider who is not a physician or qualified Advanced Practice Health Care Provider are denied.

**2. CPT/HCPCS Codes Required:**
| Codes | Source |
|-------|--------|
| All CPT codes | Inline (policy text) |

**3. Modifiers:**  
N/A

**4. Other Codes/ICD:**  
N/A

**5. Denial Conditions:**
- INCIDENT_TO_BILLING
- INVALID_SUPERVISOR

**6. Detection Logic:**  
IF billing_method = 'INCIDENT_TO' AND supervising_provider_type NOT IN ('MD', 'DO', 'NP', 'PA', 'CNS') THEN DENY

**7. Simulated Claims:**

| Claim | DOS | Code | Result |
|-------|-----|------|--------|
| CLM-001 | 2025-01-15 | XXXXX | **PAID** |
| CLM-002 | 2025-01-15 | XXXXX | **DENIED: APHCP-INVALID-SUPER** |

---

### RULE APHCP-009: Missing Supervising Provider NPI
**Severity:** 🔴 CRITICAL

**1. Denial Code Description:**  
`APHCP-NO-SUPER-NPI` - Claims billed incident-to a supervising provider who does not have their own NPI number are denied.

**2. CPT/HCPCS Codes Required:**
| Codes | Source |
|-------|--------|
| All CPT codes | Inline (policy text) |

**3. Modifiers:**  
N/A

**4. Other Codes/ICD:**  
N/A

**5. Denial Conditions:**
- INCIDENT_TO_BILLING
- SUPERVISOR_NO_NPI

**6. Detection Logic:**  
IF billing_method = 'INCIDENT_TO' AND supervising_provider_has_npi = FALSE THEN DENY

**7. Simulated Claims:**

| Claim | DOS | Code | Result |
|-------|-----|------|--------|
| CLM-001 | 2025-01-15 | XXXXX | **PAID** |
| CLM-002 | 2025-01-15 | XXXXX | **DENIED: APHCP-NO-SUPER-NPI** |

---

### RULE APHCP-010: Non-Network Provider Fee Schedule Violation
**Severity:** 🔴 CRITICAL

**1. Denial Code Description:**  
`APHCP-FEE-SCHEDULE` - Non-network Advanced Practice Health Care Providers billing above 85% of CMS-based rate or usual and customary rate have claims denied or reduced.

**2. CPT/HCPCS Codes Required:**
| Codes | Source |
|-------|--------|
| All CPT codes | Inline (policy text) |

**3. Modifiers:**  
N/A

**4. Other Codes/ICD:**  
N/A

**5. Denial Conditions:**
- NON_NETWORK
- APHCP_PROVIDER
- EXCEEDS_85_PERCENT

**6. Detection Logic:**  
IF network_status = 'NON_NETWORK' AND provider_type IN ('PA', 'NP', 'CNS') AND billed_amount > (cms_rate * 0.85) THEN DENY_OR_REDUCE

**7. Simulated Claims:**

| Claim | DOS | Code | Result |
|-------|-----|------|--------|
| CLM-001 | 2025-01-15 | XXXXX | **PAID** |
| CLM-002 | 2025-01-15 | XXXXX | **DENIED: APHCP-FEE-SCHEDULE** |

---

### LOW SEVERITY - Nice to Have
*These rules are inferred or provide additional validation.*

---

### RULE APHCP-007: Incident-To Violation
**Severity:** 🟢 LOW

**1. Denial Code Description:**  
`APHCP-INCIDENT-TO` - Claims that should be billed incident-to a supervising provider but are billed directly under APHCP NPI are subject to denial or reduced reimbursement.

**2. CPT/HCPCS Codes Required:**
| Codes | Source |
|-------|--------|
| All CPT codes | Inline (policy text) |

**3. Modifiers:**  
N/A

**4. Other Codes/ICD:**  
N/A

**5. Denial Conditions:**
- INCIDENT_TO_REQUIRED
- DIRECT_BILLING

**6. Detection Logic:**  
IF service_requires_incident_to = TRUE AND billing_npi = aphcp_npi THEN DENY

**7. Simulated Claims:**

| Claim | DOS | Code | Result |
|-------|-----|------|--------|
| CLM-001 | 2025-01-15 | XXXXX | **PAID** |
| CLM-002 | 2025-01-15 | XXXXX | **DENIED: APHCP-INCIDENT-TO** |

---

### RULE APHCP-011: Network Provider Non-Physician Fee Schedule Violation
**Severity:** 🟢 LOW

**1. Denial Code Description:**  
`APHCP-NET-FEE` - Network Advanced Practice Health Care Providers with contracted non-physician fee schedules who bill outside their contracted rates have claims denied or adjusted.

**2. CPT/HCPCS Codes Required:**
| Codes | Source |
|-------|--------|
| All CPT codes | Inline (policy text) |

**3. Modifiers:**  
N/A

**4. Other Codes/ICD:**  
N/A

**5. Denial Conditions:**
- NETWORK
- APHCP_PROVIDER
- NON_PHYSICIAN_FEE_SCHEDULE
- EXCEEDS_CONTRACT

**6. Detection Logic:**  
IF network_status = 'NETWORK' AND provider_type IN ('PA', 'NP', 'CNS') AND has_non_physician_fee_schedule = TRUE AND billed_amount > contracted_rate THEN DENY_OR_ADJUST

**7. Simulated Claims:**

| Claim | DOS | Code | Result |
|-------|-----|------|--------|
| CLM-001 | 2025-01-15 | XXXXX | **PAID** |
| CLM-002 | 2025-01-15 | XXXXX | **DENIED: APHCP-NET-FEE** |

---

### RULE APHCP-012: Auxiliary Personnel Direct Billing
**Severity:** 🟢 LOW

**1. Denial Code Description:**  
`APHCP-AUX-DIRECT` - Claims submitted directly by auxiliary personnel (nurses, medical assistants) regardless of employment status are denied.

**2. CPT/HCPCS Codes Required:**
| Codes | Source |
|-------|--------|
| All CPT codes | Inline (policy text) |

**3. Modifiers:**  
N/A

**4. Other Codes/ICD:**  
N/A

**5. Denial Conditions:**
- AUXILIARY_PERSONNEL
- DIRECT_BILLING

**6. Detection Logic:**  
IF provider_type IN ('RN', 'LPN', 'Medical Assistant', 'Auxiliary Personnel') AND billing_method = 'DIRECT' THEN DENY

**7. Simulated Claims:**

| Claim | DOS | Code | Result |
|-------|-----|------|--------|
| CLM-001 | 2025-01-15 | XXXXX | **PAID** |
| CLM-002 | 2025-01-15 | XXXXX | **DENIED: APHCP-AUX-DIRECT** |


---

## FRAUD TACTICS / EXPLOITATION PATTERNS

### HIGH RISK - Priority Detection
*These tactics have significant financial impact and should be prioritized for detection.*

---

### TACTIC APHCP-FT001: False Provider Type Declaration
**Risk Level:** 🔴 HIGH RISK

**1. Description:**  
Provider falsely declares themselves as an Advanced Practice Health Care Provider when they are actually auxiliary personnel to bypass direct billing restrictions.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|
| All CPT codes | Inline |

**3. Modifiers Misused:**  
None

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Medical assistant or nurse obtains NPI and falsely registers as NP/PA/CNS to bill directly for services they cannot legally perform.

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F1 | 99213 | Direct billing as NP | Bypass auxiliary personnel restrictions |

---

### TACTIC APHCP-FT002: Scope of Practice Expansion Fraud
**Risk Level:** 🔴 HIGH RISK

**1. Description:**  
Advanced Practice Provider bills for services outside their scope of practice by falsifying credentials or specialty certifications.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|
| Surgical codes, Specialty procedure codes | Inline |

**3. Modifiers Misused:**  
None

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
NP/PA/CNS bills for complex surgical or specialty procedures they are not licensed to perform by claiming false certifications.

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F1 | 33510 | Cardiac surgery certification | Bill for services outside scope |

---

### TACTIC APHCP-FT003: Phantom Supervising Provider
**Risk Level:** 🔴 HIGH RISK

**1. Description:**  
Provider creates fake supervising physician or uses inactive/deceased physician NPI for incident-to billing.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|
| All CPT codes | Inline |

**3. Modifiers Misused:**  
None

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Auxiliary personnel bill incident-to using fabricated or stolen physician NPI to receive higher reimbursement rates.

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F1 | 99213 | Incident-to billing | Fraudulent supervision claim |

---

### TACTIC APHCP-FT007: Auxiliary Personnel Impersonation
**Risk Level:** 🔴 HIGH RISK

**1. Description:**  
Auxiliary personnel use APHCP credentials or NPI to bill for services they performed, impersonating the licensed provider.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|
| All CPT codes | Inline |

**3. Modifiers Misused:**  
None

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Medical assistant or nurse performs services but bills under NP/PA/CNS NPI without the licensed provider's knowledge or involvement.

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F1 | 99213 | NP services | Impersonate licensed provider |

---

### TACTIC APHCP-FT010: Credential Fabrication
**Risk Level:** 🔴 HIGH RISK

**1. Description:**  
Provider fabricates or alters licensing, certification, or educational credentials to qualify as Advanced Practice Health Care Provider.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|
| All CPT codes | Inline |

**3. Modifiers Misused:**  
None

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Individual creates false nursing or medical credentials to obtain APHCP status and NPI for direct billing privileges.

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F1 | 99213 | Licensed NP | Fraudulent provider status |

---

### TACTIC APHCP-FT014: False Emergency Claims
**Risk Level:** 🔴 HIGH RISK

**1. Description:**  
APHCP claims emergency or urgent circumstances to justify services outside normal scope of practice or supervision requirements.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|
| Emergency codes, Urgent care codes | Inline |

**3. Modifiers Misused:**  
None

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Provider fabricates emergency situations to justify performing services beyond their scope or without required supervision.

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F1 | 99291 | Emergency critical care | Justify out-of-scope service |

---

### TACTIC APHCP-FT015: Supervision Documentation Fraud
**Risk Level:** 🔴 HIGH RISK

**1. Description:**  
Provider creates false documentation of physician supervision to support incident-to billing when no supervision occurred.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|
| All CPT codes | Inline |

**3. Modifiers Misused:**  
None

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
APHCP creates backdated or fabricated supervision notes, physician signatures, or presence documentation to support incident-to claims.

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F1 | 99213 | Physician supervised | False supervision claim |

---

### TACTIC APHCP-FT018: Expired License Continuation
**Risk Level:** 🔴 HIGH RISK

**1. Description:**  
APHCP continues billing after license expiration, using outdated credentials or delayed renewal documentation.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|
| All CPT codes | Inline |

**3. Modifiers Misused:**  
None

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Provider continues to bill for services after license expires, hoping delayed detection or claiming renewal is 'in process'.

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F1 | 99213 | Licensed provider | Continue billing with expired license |

---

### TACTIC APHCP-FT020: Specialty Misrepresentation
**Risk Level:** 🔴 HIGH RISK

**1. Description:**  
APHCP falsely claims specialty certification or training to justify billing for specialized services outside their actual competency.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|
| Specialty procedure codes, Complex E&M codes | Inline |

**3. Modifiers Misused:**  
None

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Provider claims false specialty credentials (cardiology, oncology, etc.) to bill for specialized services they are not qualified to perform.

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F1 | 93306 | Cardiology NP | Bill for specialized services |

---

### MEDIUM RISK - Standard Detection
*These tactics should be monitored as part of routine fraud detection.*

---

### TACTIC APHCP-FT004: Cross-State Licensing Fraud
**Risk Level:** 🟡 MEDIUM RISK

**1. Description:**  
Provider bills for services in states where they are not licensed by using false addresses or claiming temporary licenses.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|
| All CPT codes | Inline |

**3. Modifiers Misused:**  
None

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
APHCP provides services in unlicensed states but bills using licensed state address or fabricates temporary licensing documentation.

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F1 | 99213 | Licensed provider | Hide unlicensed practice |

---

### TACTIC APHCP-FT005: Fee Schedule Manipulation
**Risk Level:** 🟡 MEDIUM RISK

**1. Description:**  
Non-network APHCP bills at full physician rates instead of required 85% rate by manipulating billing systems or using physician NPIs.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|
| All CPT codes | Inline |

**3. Modifiers Misused:**  
None

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Provider submits claims using physician NPI or manipulates provider type in billing system to receive 100% instead of 85% reimbursement.

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F1 | 99213 | Physician services | Avoid 85% rate reduction |

---

### TACTIC APHCP-FT006: Incident-To Avoidance Scheme
**Risk Level:** 🟡 MEDIUM RISK

**1. Description:**  
Provider bills directly under APHCP NPI for services that should be billed incident-to, avoiding supervision requirements and documentation.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|
| E&M codes, Procedure codes requiring supervision | Inline |

**3. Modifiers Misused:**  
None

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
APHCP bills directly for services requiring physician supervision to avoid incident-to billing requirements and documentation.

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F1 | 99213 | Independent practice | Avoid supervision requirements |

---

### TACTIC APHCP-FT008: Retroactive Supervision Claims
**Risk Level:** 🟡 MEDIUM RISK

**1. Description:**  
Provider retroactively claims physician supervision for services performed independently to justify incident-to billing.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|
| All CPT codes | Inline |

**3. Modifiers Misused:**  
None

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
APHCP performs services independently then retroactively fabricates physician supervision documentation to bill incident-to at higher rates.

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F1 | 99213 | Supervised care | Fabricate supervision for higher reimbursement |

---

### TACTIC APHCP-FT009: Network Status Misrepresentation
**Risk Level:** 🟡 MEDIUM RISK

**1. Description:**  
Non-network APHCP falsely claims network status to receive higher reimbursement rates and avoid fee schedule limitations.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|
| All CPT codes | Inline |

**3. Modifiers Misused:**  
None

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Provider uses false network credentials or expired contracts to bill at network rates instead of limited non-network rates.

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F1 | 99213 | Network provider | Receive higher reimbursement |

---

### TACTIC APHCP-FT011: Service Bundling Manipulation
**Risk Level:** 🟡 MEDIUM RISK

**1. Description:**  
Provider unbundles services that should be reported together or bills multiple APHCPs for same patient encounter to maximize reimbursement.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|
| E&M codes, Procedure codes | Inline |

**3. Modifiers Misused:**  
25, 59, XE, XP, XS, XU

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Multiple APHCPs bill separately for same patient encounter or provider unbundles related services across multiple claims.

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F1 | 99213 | Separate E&M | Unbundle related services |
| CLM-F2 | 99213 | Different provider | Double billing |

---

### TACTIC APHCP-FT012: Upcoding by Provider Type
**Risk Level:** 🟡 MEDIUM RISK

**1. Description:**  
APHCP bills for higher level services than actually provided, claiming complexity that justifies physician-level care.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|
| 99213, 99214, 99215, Complex procedure codes | Inline |

**3. Modifiers Misused:**  
None

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Provider documents false complexity or severity to justify billing higher level E&M codes or procedures beyond their typical scope.

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F1 | 99215 | High complexity | Maximize reimbursement |

---

### TACTIC APHCP-FT013: Split Billing Across Dates
**Risk Level:** 🟡 MEDIUM RISK

**1. Description:**  
Provider splits single encounter across multiple dates to avoid detection of duplicate services or supervision requirements.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|
| All CPT codes | Inline |

**3. Modifiers Misused:**  
None

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Single patient encounter is billed across multiple dates to make it appear as separate services and avoid same-day edits.

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F1 | 99213 | Initial visit | Split single encounter |
| CLM-F2 | 99213 | Follow-up | Avoid same-day detection |

---

### TACTIC APHCP-FT016: Patient Encounter Multiplication
**Risk Level:** 🟡 MEDIUM RISK

**1. Description:**  
Provider bills multiple APHCPs for single patient encounter, claiming each provided distinct services.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|
| E&M codes, Consultation codes | Inline |

**3. Modifiers Misused:**  
25, XP

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Multiple APHCPs bill for same patient visit, each claiming to have provided separate, distinct services during single encounter.

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F1 | 99213 | Primary assessment | Multiple provider billing |
| CLM-F2 | 99213 | Secondary assessment | Duplicate billing |

---

### TACTIC APHCP-FT017: Telehealth Supervision Fraud
**Risk Level:** 🟡 MEDIUM RISK

**1. Description:**  
Provider claims remote physician supervision for telehealth services when no actual supervision or communication occurred.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|
| Telehealth codes, E&M codes with telehealth modifiers | Inline |

**3. Modifiers Misused:**  
95, GT

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
APHCP bills for telehealth services claiming physician supervision when physician was not available or involved in the telehealth encounter.

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F1 | 99213 | Supervised telehealth | False supervision claim |

---

### TACTIC APHCP-FT019: Facility vs Professional Billing Fraud
**Risk Level:** 🟡 MEDIUM RISK

**1. Description:**  
APHCP bills professional services when employed by facility that should bill facility fees, or vice versa.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|
| All CPT codes | Inline |

**3. Modifiers Misused:**  
26, TC

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Provider manipulates billing relationship with facility to maximize reimbursement by billing both professional and facility components.

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F1 | 99213 | Independent billing | Double billing with facility |


---

## Summary Tables

### Denial Rules Summary (Sorted by Severity)
| Severity | Rule ID | Denial Code | Description | Key Condition |
|----------|---------|-------------|-------------|---------------|
| 🔴 CRITICAL | APHCP-001 | APHCP-NPP-DIRECT | Non-Physician Provider Direct Billi... | NONPHYSICIAN_PROVIDER_NPI |
| 🔴 CRITICAL | APHCP-002 | APHCP-NO-NPI | Advanced Practice Provider Without ... | APHCP_PROVIDER |
| 🔴 CRITICAL | APHCP-003 | APHCP-SCOPE | Out of Scope Practice | APHCP_PROVIDER |
| 🔴 CRITICAL | APHCP-004 | APHCP-NON-PHYS-SVC | Non-Physician Service Requirement | APHCP_PROVIDER |
| 🔴 CRITICAL | APHCP-005 | APHCP-UNLICENSED | Unlicensed State Practice | APHCP_PROVIDER |
| 🔴 CRITICAL | APHCP-006 | APHCP-NOT-COVERED | Non-Covered Service | NOT_COVERED_SERVICE |
| 🔴 CRITICAL | APHCP-008 | APHCP-INVALID-SUPER | Invalid Supervising Provider | INCIDENT_TO_BILLING |
| 🔴 CRITICAL | APHCP-009 | APHCP-NO-SUPER-NPI | Missing Supervising Provider NPI | INCIDENT_TO_BILLING |
| 🔴 CRITICAL | APHCP-010 | APHCP-FEE-SCHEDULE | Non-Network Provider Fee Schedule V... | NON_NETWORK |
| 🟢 LOW | APHCP-007 | APHCP-INCIDENT-TO | Incident-To Violation | INCIDENT_TO_REQUIRED |
| 🟢 LOW | APHCP-011 | APHCP-NET-FEE | Network Provider Non-Physician Fee ... | NETWORK |
| 🟢 LOW | APHCP-012 | APHCP-AUX-DIRECT | Auxiliary Personnel Direct Billing | AUXILIARY_PERSONNEL |

### Fraud Tactics Summary (Sorted by Risk)
| Risk | Tactic ID | Tactic Name |
|------|-----------|-------------|
| 🔴 HIGH | APHCP-FT001 | False Provider Type Declaration |
| 🔴 HIGH | APHCP-FT002 | Scope of Practice Expansion Fraud |
| 🔴 HIGH | APHCP-FT003 | Phantom Supervising Provider |
| 🔴 HIGH | APHCP-FT007 | Auxiliary Personnel Impersonation |
| 🔴 HIGH | APHCP-FT010 | Credential Fabrication |
| 🔴 HIGH | APHCP-FT014 | False Emergency Claims |
| 🔴 HIGH | APHCP-FT015 | Supervision Documentation Fraud |
| 🔴 HIGH | APHCP-FT018 | Expired License Continuation |
| 🔴 HIGH | APHCP-FT020 | Specialty Misrepresentation |
| 🟡 MEDIUM | APHCP-FT004 | Cross-State Licensing Fraud |
| 🟡 MEDIUM | APHCP-FT005 | Fee Schedule Manipulation |
| 🟡 MEDIUM | APHCP-FT006 | Incident-To Avoidance Scheme |
| 🟡 MEDIUM | APHCP-FT008 | Retroactive Supervision Claims |
| 🟡 MEDIUM | APHCP-FT009 | Network Status Misrepresentation |
| 🟡 MEDIUM | APHCP-FT011 | Service Bundling Manipulation |
| 🟡 MEDIUM | APHCP-FT012 | Upcoding by Provider Type |
| 🟡 MEDIUM | APHCP-FT013 | Split Billing Across Dates |
| 🟡 MEDIUM | APHCP-FT016 | Patient Encounter Multiplication |
| 🟡 MEDIUM | APHCP-FT017 | Telehealth Supervision Fraud |
| 🟡 MEDIUM | APHCP-FT019 | Facility vs Professional Billing Fraud |

---

## Attachments


---

*Generated by Pattern Discovery Agent on 2026-01-30 13:32:47*