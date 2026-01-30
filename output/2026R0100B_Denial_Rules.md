# B Bundle Codes Policy - Denial Rules & Fraud Tactics

**Policy Number:** 2026R0100B  
**Generated:** 2026-01-30 13:47  

---

## Policy Summary

UnitedHealthcare Commercial and Individual Exchange policy for B Bundle Codes - services that are never separately reimbursable as they are bundled into payment for other services, regardless of modifiers or billing circumstances.

---

## Code Reference Tables

### Inline Codes (from policy text)
| Code | Type |
|------|------|
| 20930 | CPT |
| 20936 | CPT |
| 22841 | CPT |
| 34839 | CPT |
| 36000 | CPT |
| 38204 | CPT |
| 38225 | CPT |
| 38226 | CPT |
| 38227 | CPT |
| 77417 | CPT |
| 90885 | CPT |
| 90887 | CPT |
| 90889 | CPT |
| 92352 | CPT |
| 92353 | CPT |
| 92354 | CPT |
| 92355 | CPT |
| 92358 | CPT |
| 92371 | CPT |
| 92531 | CPT |
| 92532 | CPT |
| 92533 | CPT |
| 92534 | CPT |
| 93740 | CPT |
| 93770 | CPT |
| 94150 | CPT |
| 96902 | CPT |
| 97010 | CPT |
| 97602 | CPT |
| 99002 | CPT |
| 99024 | CPT |
| 99070 | CPT |
| 99071 | CPT |
| 99072 | CPT |
| 99080 | CPT |
| 99288 | CPT |
| 99366 | CPT |
| 99367 | CPT |
| 99368 | CPT |
| 99485 | CPT |
| 99486 | CPT |
| A4270 | HCPCS |
| A4550 | HCPCS |
| All B Bundle codes | Code |
| G0269 | HCPCS |
| G0501 | HCPCS |
| Q3031 | HCPCS |
| R0076 | HCPCS |


---

## DENIAL RULES

### CRITICAL SEVERITY - Must Implement
*These rules are explicitly stated as denial triggers in the policy text.*

---

### RULE BBL-001: B Bundle Code Never Reimbursable
**Severity:** 🔴 CRITICAL

**1. Denial Code Description:**  
`BBL-BUNDLE` - B Bundle codes are not reimbursable services regardless of whether they are billed alone or in conjunction with other services. Payment is always bundled into other services.

**2. CPT/HCPCS Codes Required:**
| Codes | Source |
|-------|--------|
| R0076, 20930, 20936, 22841, 34839, 36000, 38204, 38225, 38226, 38227... | Inline (policy text) |

**3. Modifiers:**  
No modifier will allow separate reimbursement for B Bundle codes

**4. Other Codes/ICD:**  
N/A

**5. Denial Conditions:**
- ANY_DATE
- ANY_PROVIDER
- ANY_MODIFIER
- STANDALONE_OR_COMBINATION

**6. Detection Logic:**  
IF code IN (B_Bundle_List) THEN DENY with BBL-BUNDLE regardless of modifiers, date, provider, or other services billed

**7. Simulated Claims:**

| Claim | DOS | Code | Result |
|-------|-----|------|--------|
| CLM-001 | 2025-01-15 | 99002 | **DENIED: BBL-BUNDLE** |
| CLM-002 | 2025-01-15 | 99024 | **DENIED: BBL-BUNDLE** |
| CLM-003 | 2025-01-15 | 90885 | **DENIED: BBL-BUNDLE** |

---

### RULE BBL-002: B Bundle Code with Modifier Still Denied
**Severity:** 🔴 CRITICAL

**1. Denial Code Description:**  
`BBL-MOD-DENY` - B Bundle codes are not reimbursable with or without a modifier. Any modifier appended to a B Bundle code will not override the bundling status.

**2. CPT/HCPCS Codes Required:**
| Codes | Source |
|-------|--------|
| R0076, 20930, 20936, 22841, 34839, 36000, 38204, 38225, 38226, 38227... | Inline (policy text) |

**3. Modifiers:**  
All modifiers (including 59, XE, XP, XS, XU, 25, 26, TC, etc.) are ineffective for B Bundle codes

**4. Other Codes/ICD:**  
N/A

**5. Denial Conditions:**
- B_BUNDLE_CODE
- ANY_MODIFIER_PRESENT

**6. Detection Logic:**  
IF code IN (B_Bundle_List) AND modifier IS NOT NULL THEN DENY with BBL-MOD-DENY

**7. Simulated Claims:**

| Claim | DOS | Code | Result |
|-------|-----|------|--------|
| CLM-004 | 2025-01-15 | 99002 | **DENIED: BBL-MOD-DENY** |
| CLM-005 | 2025-01-15 | 92531 | **DENIED: BBL-MOD-DENY** |
| CLM-006 | 2025-01-15 | 97010 | **DENIED: BBL-MOD-DENY** |

---

### RULE BBL-003: B Bundle Code Billed with Other Services
**Severity:** 🔴 CRITICAL

**1. Denial Code Description:**  
`BBL-COMBO-DENY` - B Bundle codes are not separately reimbursable even when billed in conjunction with other covered services on the same claim or date of service.

**2. CPT/HCPCS Codes Required:**
| Codes | Source |
|-------|--------|
| R0076, 20930, 20936, 22841, 34839, 36000, 38204, 38225, 38226, 38227... | Inline (policy text) |

**3. Modifiers:**  
N/A - applies regardless of modifiers

**4. Other Codes/ICD:**  
Any other CPT/HCPCS codes billed on same claim

**5. Denial Conditions:**
- B_BUNDLE_CODE
- OTHER_SERVICES_PRESENT

**6. Detection Logic:**  
IF claim contains B_Bundle_Code AND other_non_bundle_codes THEN DENY B_Bundle_Code with BBL-COMBO-DENY, PAY other eligible codes

**7. Simulated Claims:**

| Claim | DOS | Code | Result |
|-------|-----|------|--------|
| CLM-007 | 2025-01-15 | XXXXX | **99213 PAID, 99002 DENIED: BBL-COMBO-DENY** |
| CLM-008 | 2025-01-15 | XXXXX | **36415 PAID, 36000 DENIED: BBL-COMBO-DENY** |
| CLM-009 | 2025-01-15 | XXXXX | **92557 PAID, 92531 DENIED: BBL-COMBO-DENY** |

---

### RULE BBL-004: CMS Status Code B Alignment
**Severity:** 🔴 CRITICAL

**1. Denial Code Description:**  
`BBL-CMS-ALIGN` - All codes assigned status code 'B' on the CMS National Physician Fee Schedule Relative Value File are not separately payable, consistent with CMS bundling policy.

**2. CPT/HCPCS Codes Required:**
| Codes | Source |
|-------|--------|
| R0076, 20930, 20936, 22841, 34839, 36000, 38204, 38225, 38226, 38227... | Inline (policy text) |

**3. Modifiers:**  
N/A

**4. Other Codes/ICD:**  
N/A

**5. Denial Conditions:**
- CMS_STATUS_B
- COVERED_SERVICE

**6. Detection Logic:**  
IF code.cms_status = 'B' AND service_covered = TRUE THEN DENY with BBL-CMS-ALIGN (payment subsumed by other services)

**7. Simulated Claims:**

| Claim | DOS | Code | Result |
|-------|-----|------|--------|
| CLM-010 | 2025-01-15 | 99288 | **DENIED: BBL-CMS-ALIGN** |
| CLM-011 | 2025-01-15 | A4270 | **DENIED: BBL-CMS-ALIGN** |
| CLM-012 | 2025-01-15 | G0269 | **DENIED: BBL-CMS-ALIGN** |

---

### RULE BBL-005: Commercial and Individual Exchange Application
**Severity:** 🔴 CRITICAL

**1. Denial Code Description:**  
`BBL-PLAN-SCOPE` - B Bundle code denial applies to all UnitedHealthcare Commercial benefit plans and Individual Exchange plans (except Mississippi) regardless of network status.

**2. CPT/HCPCS Codes Required:**
| Codes | Source |
|-------|--------|
| R0076, 20930, 20936, 22841, 34839, 36000, 38204, 38225, 38226, 38227... | Inline (policy text) |

**3. Modifiers:**  
N/A

**4. Other Codes/ICD:**  
N/A

**5. Denial Conditions:**
- COMMERCIAL_PLAN
- INDIVIDUAL_EXCHANGE_NON_MS
- NETWORK_OR_NON_NETWORK

**6. Detection Logic:**  
IF plan_type IN ('Commercial', 'Individual_Exchange') AND state != 'MS' AND code IN (B_Bundle_List) THEN DENY with BBL-PLAN-SCOPE

**7. Simulated Claims:**

| Claim | DOS | Code | Result |
|-------|-----|------|--------|
| CLM-013 | 2025-01-15 | 99070 | **DENIED: BBL-PLAN-SCOPE** |
| CLM-014 | 2025-01-15 | 99071 | **DENIED: BBL-PLAN-SCOPE** |
| CLM-015 | 2025-01-15 | 99072 | **DENIED: BBL-PLAN-SCOPE** |

---

### RULE BBL-006: Professional Services Form Requirement
**Severity:** 🔴 CRITICAL

**1. Denial Code Description:**  
`BBL-FORM-REQ` - B Bundle code policy applies only to services reported using CMS-1500 form or electronic equivalent. Services on other claim forms may have different bundling rules.

**2. CPT/HCPCS Codes Required:**
| Codes | Source |
|-------|--------|
| R0076, 20930, 20936, 22841, 34839, 36000, 38204, 38225, 38226, 38227... | Inline (policy text) |

**3. Modifiers:**  
N/A

**4. Other Codes/ICD:**  
N/A

**5. Denial Conditions:**
- CMS_1500_FORM
- ELECTRONIC_EQUIVALENT

**6. Detection Logic:**  
IF claim_form = 'CMS-1500' OR claim_form = 'Electronic_837P' AND code IN (B_Bundle_List) THEN DENY with BBL-FORM-REQ

**7. Simulated Claims:**

| Claim | DOS | Code | Result |
|-------|-----|------|--------|
| CLM-016 | 2025-01-15 | 99080 | **DENIED: BBL-FORM-REQ** |
| CLM-017 | 2025-01-15 | 99366 | **DENIED: BBL-FORM-REQ** |
| CLM-018 | 2025-01-15 | 99367 | **NOT SUBJECT TO BBL POLICY** |

---

### RULE BBL-007: Incident-to Service Bundling
**Severity:** 🔴 CRITICAL

**1. Denial Code Description:**  
`BBL-INCIDENT` - Services that are incident to other services (like telephone calls from hospital nurses) are bundled and not separately reimbursable as their payment is subsumed by the primary service.

**2. CPT/HCPCS Codes Required:**
| Codes | Source |
|-------|--------|
| 99366, 99367, 99368, 99485, 99486, 99288 | Inline (policy text) |

**3. Modifiers:**  
N/A

**4. Other Codes/ICD:**  
Primary service codes that subsume the incident-to services

**5. Denial Conditions:**
- INCIDENT_TO_SERVICE
- PRIMARY_SERVICE_BILLED

**6. Detection Logic:**  
IF code IN (incident_to_codes) THEN DENY with BBL-INCIDENT (payment included in primary service)

**7. Simulated Claims:**

| Claim | DOS | Code | Result |
|-------|-----|------|--------|
| CLM-019 | 2025-01-15 | 99366 | **DENIED: BBL-INCIDENT** |
| CLM-020 | 2025-01-15 | 99288 | **DENIED: BBL-INCIDENT** |
| CLM-021 | 2025-01-15 | 99485 | **DENIED: BBL-INCIDENT** |

---

### RULE BBL-008: Supply and Material Bundling
**Severity:** 🔴 CRITICAL

**1. Denial Code Description:**  
`BBL-SUPPLY` - Certain supplies and materials (A codes) are bundled into the primary procedure and not separately reimbursable.

**2. CPT/HCPCS Codes Required:**
| Codes | Source |
|-------|--------|
| A4270, A4550 | Inline (policy text) |

**3. Modifiers:**  
N/A

**4. Other Codes/ICD:**  
Primary procedure codes that include these supplies

**5. Denial Conditions:**
- SUPPLY_CODE
- BUNDLED_SUPPLY

**6. Detection Logic:**  
IF code IN ('A4270', 'A4550') THEN DENY with BBL-SUPPLY (included in procedure payment)

**7. Simulated Claims:**

| Claim | DOS | Code | Result |
|-------|-----|------|--------|
| CLM-022 | 2025-01-15 | A4270 | **DENIED: BBL-SUPPLY** |
| CLM-023 | 2025-01-15 | A4550 | **DENIED: BBL-SUPPLY** |

---

### RULE BBL-009: Diagnostic Service Bundling
**Severity:** 🔴 CRITICAL

**1. Denial Code Description:**  
`BBL-DIAG` - Certain diagnostic services and components are bundled into comprehensive diagnostic procedures and not separately billable.

**2. CPT/HCPCS Codes Required:**
| Codes | Source |
|-------|--------|
| 92352, 92353, 92354, 92355, 92358, 92371, 92531, 92532, 92533, 92534 | Inline (policy text) |

**3. Modifiers:**  
N/A

**4. Other Codes/ICD:**  
Comprehensive diagnostic procedure codes

**5. Denial Conditions:**
- DIAGNOSTIC_COMPONENT
- COMPREHENSIVE_PROCEDURE

**6. Detection Logic:**  
IF code IN (diagnostic_bundle_codes) THEN DENY with BBL-DIAG (included in comprehensive test)

**7. Simulated Claims:**

| Claim | DOS | Code | Result |
|-------|-----|------|--------|
| CLM-024 | 2025-01-15 | 92531 | **DENIED: BBL-DIAG** |
| CLM-025 | 2025-01-15 | 92352 | **DENIED: BBL-DIAG** |
| CLM-026 | 2025-01-15 | 92371 | **DENIED: BBL-DIAG** |

---

### RULE BBL-010: Administrative Service Bundling
**Severity:** 🔴 CRITICAL

**1. Denial Code Description:**  
`BBL-ADMIN` - Administrative services, special reports, and handling fees are bundled into the primary service and not separately reimbursable.

**2. CPT/HCPCS Codes Required:**
| Codes | Source |
|-------|--------|
| 99002, 99024, 99070, 99071, 99072, 99080 | Inline (policy text) |

**3. Modifiers:**  
N/A

**4. Other Codes/ICD:**  
Primary service codes that include administrative components

**5. Denial Conditions:**
- ADMINISTRATIVE_SERVICE
- SPECIAL_REPORT
- HANDLING_FEE

**6. Detection Logic:**  
IF code IN (admin_bundle_codes) THEN DENY with BBL-ADMIN (administrative cost included in primary service)

**7. Simulated Claims:**

| Claim | DOS | Code | Result |
|-------|-----|------|--------|
| CLM-027 | 2025-01-15 | 99070 | **DENIED: BBL-ADMIN** |
| CLM-028 | 2025-01-15 | 99080 | **DENIED: BBL-ADMIN** |
| CLM-029 | 2025-01-15 | 99002 | **DENIED: BBL-ADMIN** |


---

## FRAUD TACTICS / EXPLOITATION PATTERNS

### HIGH RISK - Priority Detection
*These tactics have significant financial impact and should be prioritized for detection.*

---

### TACTIC BBL-FT001: Modifier Bypass Attempt
**Risk Level:** 🔴 HIGH RISK

**1. Description:**  
Provider attempts to bill B Bundle codes with various modifiers (59, XE, XP, XS, XU, 25, etc.) hoping the system will override the bundling edit and pay separately.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|
| 99002, 99024, 99070, 99071, 99072, 99080, 99288, 99366, 99367, 99368 | Inline |

**3. Modifiers Misused:**  
59, XE, XP, XS, XU, 25, 26, TC

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Provider adds unbundling modifiers to B Bundle codes claiming they are distinct services, hoping automated systems will pay without manual review.

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F1 | 99002 | Distinct procedural service | Bypass bundling edit |
| CLM-F2 | 99288 | Separate encounter | Circumvent B Bundle rule |
| CLM-F3 | 99070 | Significant E&M | Generate improper payment |

---

### TACTIC BBL-FT002: Date Splitting Scheme
**Risk Level:** 🔴 HIGH RISK

**1. Description:**  
Provider splits B Bundle services across multiple dates of service to avoid same-day bundling edits, billing incident-to services on different days than the primary service.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|
| 99366, 99367, 99368, 99485, 99486, 99288 | Inline |

**3. Modifiers Misused:**  
None

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Provider bills team conferences, remote monitoring, or physician direction services on dates different from the primary service to make them appear as standalone services.

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F4 | 99213 | Office visit | Primary service |
| CLM-F5 | 99366 | Team conference next day | Avoid bundling with office visit |
| CLM-F6 | 99288 | Physician direction | Generate separate payment |

---

### TACTIC BBL-FT003: Provider Splitting Fraud
**Risk Level:** 🔴 HIGH RISK

**1. Description:**  
Provider bills B Bundle codes under different NPIs or TINs within the same practice, hoping to avoid bundling edits that may only check same-provider combinations.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|
| 92531, 92532, 92533, 92534, 92352, 92353, 92354, 92355 | Inline |

**3. Modifiers Misused:**  
None or various

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Provider uses multiple NPIs (physician, nurse, technician) to bill bundled diagnostic components separately, claiming different providers performed each test.

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F7 | 92557 | Comprehensive hearing test by physician | Primary billable service |
| CLM-F8 | 92531 | Nystagmus test by technician | Bill bundled component separately |
| CLM-F9 | 92352 | Hearing aid check by audiologist | Unbundle included service |

---

### TACTIC BBL-FT006: Documentation Fabrication
**Risk Level:** 🔴 HIGH RISK

**1. Description:**  
Provider creates false documentation to justify billing B Bundle codes as standalone services, claiming they were not incident-to or bundled with other services.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|
| 99366, 99367, 99368, 99485, 99486, 99288 | Inline |

**3. Modifiers Misused:**  
None

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Provider fabricates medical records showing team conferences or remote monitoring as independent services unrelated to any primary care, when they were actually incident-to services.

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F16 | 99366 | N/A | Was incident-to office visit same day |
| CLM-F17 | 99485 | N/A | Was part of chronic care management |
| CLM-F18 | 99288 | N/A | Was incident-to emergency department visit |

---

### TACTIC BBL-FT008: Phantom Service Creation
**Risk Level:** 🔴 HIGH RISK

**1. Description:**  
Provider creates entirely fictitious services or procedures to justify billing B Bundle codes, claiming they performed additional work beyond the bundled service.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|
| 90885, 90887, 90889, 96902, 97010, 97602 | Inline |

**3. Modifiers Misused:**  
59, XE

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Provider documents non-existent psychiatric services, physical therapy, or wound care to justify billing bundled codes as separate procedures.

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F22 | 90885 | Separate psychiatric evaluation | No evaluation performed - bundled service |
| CLM-F23 | 97010 | Additional hot/cold therapy | No separate therapy - bundled with PT |
| CLM-F24 | 96902 | Independent biofeedback session | No separate session - bundled component |

---

### TACTIC BBL-FT009: Surgical Bundling Bypass
**Risk Level:** 🔴 HIGH RISK

**1. Description:**  
Provider bills bundled surgical components (vascular access, bone grafting) as separate procedures using modifiers or different dates to avoid surgical package bundling.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|
| 36000, 20930, 20936, 22841, 34839 | Inline |

**3. Modifiers Misused:**  
59, XS, 78, 79

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Provider claims vascular access or bone grafting were unrelated to the primary surgery or performed during a different operative session to justify separate billing.

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F25 | 36000 | Separate vascular access procedure | Was part of primary surgery |
| CLM-F26 | 20930 | Separate bone graft procedure | Bundled with spinal fusion |
| CLM-F27 | 22841 | Return to OR for instrumentation | Was planned part of original surgery |

---

### MEDIUM RISK - Standard Detection
*These tactics should be monitored as part of routine fraud detection.*

---

### TACTIC BBL-FT004: Upcoding to Non-Bundle Codes
**Risk Level:** 🟡 MEDIUM RISK

**1. Description:**  
Provider bills higher-level, non-bundled codes instead of the appropriate B Bundle codes to generate payment for services that should be bundled.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|
| 99070, 99071, 99072, A4270, A4550 | Inline |

**3. Modifiers Misused:**  
Various

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Provider substitutes B Bundle supply codes with higher-level procedure codes or uses evaluation codes instead of administrative codes.

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F10 | 99213 | Office visit for supply discussion | Should be 99070 (special supplies) - bundled |
| CLM-F11 | 36415 | Venipuncture | Should be 99002 (specimen handling) - bundled |
| CLM-F12 | 99211 | Nurse visit for supplies | Should be A4270 (supply) - bundled |

---

### TACTIC BBL-FT005: Facility vs Professional Split
**Risk Level:** 🟡 MEDIUM RISK

**1. Description:**  
Provider attempts to bill B Bundle codes under different facility types or claim forms (professional vs institutional) to circumvent the CMS-1500 specific bundling policy.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|
| 99002, 99024, 36000, 77417, 94150 | Inline |

**3. Modifiers Misused:**  
26, TC

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Provider bills B Bundle codes on UB-04 institutional claims or splits professional/technical components hoping different claim forms have different bundling rules.

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F13 | 77417 | Facility radiation therapy guidance | Avoid CMS-1500 B Bundle rule |
| CLM-F14 | 77417 | Professional component only | Split bundled service |
| CLM-F15 | 77417 | Technical component only | Generate separate payment |

---

### TACTIC BBL-FT007: State Exception Exploitation
**Risk Level:** 🟡 MEDIUM RISK

**1. Description:**  
Provider falsely claims services were provided in Mississippi (excluded from Individual Exchange policy) or misrepresents plan type to avoid B Bundle code denials.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|
| All B Bundle codes | Inline |

**3. Modifiers Misused:**  
None

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Provider submits claims with incorrect service location (Mississippi) or wrong plan identification to circumvent policy scope restrictions.

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F19 | 99070 | Service in Mississippi | Avoid policy application |
| CLM-F20 | 99002 | Medicare patient | Wrong policy application |
| CLM-F21 | 99080 | Medicaid coverage | Circumvent bundling rule |

---

### TACTIC BBL-FT010: Pathology Component Unbundling
**Risk Level:** 🟡 MEDIUM RISK

**1. Description:**  
Provider attempts to bill pathology consultation codes (38204, 38225, 38226, 38227) separately when they are bundled components of comprehensive pathology services.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|
| 38204, 38225, 38226, 38227 | Inline |

**3. Modifiers Misused:**  
26, TC, 59

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Provider splits pathology services into consultation and technical components or bills multiple consultation codes for the same specimen analysis.

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F28 | 38204 | Professional pathology consultation | Bundled with comprehensive path service |
| CLM-F29 | 38225 | Separate bone marrow interpretation | Included in primary pathology service |
| CLM-F30 | 38226 | Additional tissue examination | Bundled component of pathology workup |

---

### TACTIC BBL-FT011: Cardiology Monitoring Fraud
**Risk Level:** 🟡 MEDIUM RISK

**1. Description:**  
Provider bills cardiac monitoring and electrophysiology bundled codes (93740, 93770) as separate services using various justifications and modifiers.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|
| 93740, 93770 | Inline |

**3. Modifiers Misused:**  
26, TC, 59, XE

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Provider claims temperature monitoring or ventricular assist device interrogation were separate from the primary cardiac procedure or performed independently.

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F31 | 93740 | Professional temperature monitoring | Bundled with cardiac procedure |
| CLM-F32 | 93770 | Separate VAD interrogation | Included in comprehensive cardiac care |
| CLM-F33 | 93740 | Different encounter monitoring | Same encounter as primary procedure |

---

### TACTIC BBL-FT012: G-Code Manipulation
**Risk Level:** 🟡 MEDIUM RISK

**1. Description:**  
Provider misuses temporary G-codes (G0269, G0501) or Q-codes (Q3031) that are bundled, attempting to bill them with modifiers or as standalone services.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|
| G0269, G0501, Q3031 | Inline |

**3. Modifiers Misused:**  
59, XE, XP, XS

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Provider bills temporary or transitional codes that are bundled into other services, claiming they represent separate billable activities.

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F34 | G0269 | Separate placement service | Bundled with primary procedure |
| CLM-F35 | G0501 | Different encounter resource | Included in comprehensive service |
| CLM-F36 | Q3031 | Additional collagen matrix | Bundled supply component |

---

### TACTIC BBL-FT013: Radiology Component Splitting
**Risk Level:** 🟡 MEDIUM RISK

**1. Description:**  
Provider attempts to unbundle radiation therapy guidance (77417) by billing professional and technical components separately or with other radiology codes.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|
| 77417 | Inline |

**3. Modifiers Misused:**  
26, TC, 59

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Provider splits bundled radiation therapy guidance into multiple billable components or bills it separately from the primary radiation treatment.

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F37 | 77417 | Professional guidance component | Bundled with radiation treatment |
| CLM-F38 | 77417 | Technical guidance component | Included in treatment delivery |
| CLM-F39 | 77417 | Separate guidance session | Bundled component of same treatment |

---

### TACTIC BBL-FT015: Cross-Plan Billing Scheme
**Risk Level:** 🟡 MEDIUM RISK

**1. Description:**  
Provider submits the same B Bundle code claims to multiple insurance plans or coordination of benefits scenarios, hoping one payer will process without applying bundling rules.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|
| All B Bundle codes | Inline |

**3. Modifiers Misused:**  
None

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Provider bills primary and secondary insurance separately for B Bundle codes, or submits to different UnitedHealthcare plan types hoping for inconsistent policy application.

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F43 | 99002 | Primary insurance claim | Test bundling enforcement |
| CLM-F44 | 99002 | Secondary insurance claim | Double billing attempt |
| CLM-F45 | 99002 | Coordination of benefits | Circumvent UHC policy |

---

### TACTIC BBL-FT016: Retroactive Claim Manipulation
**Risk Level:** 🟡 MEDIUM RISK

**1. Description:**  
Provider submits corrected claims or adjustments to previously denied B Bundle codes, hoping to bypass automated edits during the adjustment process.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|
| All B Bundle codes | Inline |

**3. Modifiers Misused:**  
Various

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Provider resubmits denied B Bundle claims as corrections or adjustments with minimal changes, hoping manual processing will overlook the bundling restriction.

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F46 | 99070 | N/A | Initial attempt |
| CLM-F47 | 99070 | Claim correction | Bypass automated edit |
| CLM-F48 | 99070 | Date correction | Generate payment on adjustment |

---

### TACTIC BBL-FT018: Emergency Exception Fraud
**Risk Level:** 🟡 MEDIUM RISK

**1. Description:**  
Provider falsely claims B Bundle services were provided in emergency situations where normal bundling rules shouldn't apply, using emergency-related modifiers or documentation.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|
| 99288, 36000, 99002 | Inline |

**3. Modifiers Misused:**  
ET, EM, 25

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Provider claims physician direction, vascular access, or specimen handling were emergency services requiring separate reimbursement outside normal bundling rules.

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F52 | 99288 | Emergency physician direction | Bundled service claimed as emergency |
| CLM-F53 | 36000 | Emergency vascular access | Surgical bundling bypass |
| CLM-F54 | 99002 | Emergency specimen handling | Administrative bundling bypass |

---

### LOW RISK - Monitoring
*These tactics are less common but should still be monitored.*

---

### TACTIC BBL-FT014: Pulmonary Function Unbundling
**Risk Level:** 🟢 LOW RISK

**1. Description:**  
Provider bills spirometry calibration check (94150) separately from pulmonary function tests, claiming it was an independent service requiring separate reimbursement.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|
| 94150 | Inline |

**3. Modifiers Misused:**  
59, XE, 25

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Provider claims calibration check was performed independently of pulmonary function testing or on a different date to justify separate billing.

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F40 | 94150 | Separate calibration procedure | Bundled with PFT testing |
| CLM-F41 | 94150 | Significant separate service | Included in spirometry |
| CLM-F42 | 94150 | Calibration on different day | Avoid same-day bundling |

---

### TACTIC BBL-FT017: Volume-Based Bundling Bypass
**Risk Level:** 🟢 LOW RISK

**1. Description:**  
Provider bills multiple units of B Bundle codes or combines them with high-volume primary services, hoping the bundling edit won't apply to quantity-based billing.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|
| 99002, 99070, A4270, A4550 | Inline |

**3. Modifiers Misused:**  
None

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Provider bills multiple units of bundled supplies or administrative services, claiming each unit represents a separate billable event.

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F49 | 99002 | Multiple specimen handling events | Multiply bundled service payment |
| CLM-F50 | A4270 | Multiple disposable sheaths used | Generate payment for bundled supplies |
| CLM-F51 | 99070 | Two special supply items | Bill bundled supplies separately |


---

## Summary Tables

### Denial Rules Summary (Sorted by Severity)
| Severity | Rule ID | Denial Code | Description | Key Condition |
|----------|---------|-------------|-------------|---------------|
| 🔴 CRITICAL | BBL-001 | BBL-BUNDLE | B Bundle Code Never Reimbursable | ANY_DATE |
| 🔴 CRITICAL | BBL-002 | BBL-MOD-DENY | B Bundle Code with Modifier Still D... | B_BUNDLE_CODE |
| 🔴 CRITICAL | BBL-003 | BBL-COMBO-DENY | B Bundle Code Billed with Other Ser... | B_BUNDLE_CODE |
| 🔴 CRITICAL | BBL-004 | BBL-CMS-ALIGN | CMS Status Code B Alignment | CMS_STATUS_B |
| 🔴 CRITICAL | BBL-005 | BBL-PLAN-SCOPE | Commercial and Individual Exchange ... | COMMERCIAL_PLAN |
| 🔴 CRITICAL | BBL-006 | BBL-FORM-REQ | Professional Services Form Requirem... | CMS_1500_FORM |
| 🔴 CRITICAL | BBL-007 | BBL-INCIDENT | Incident-to Service Bundling | INCIDENT_TO_SERVICE |
| 🔴 CRITICAL | BBL-008 | BBL-SUPPLY | Supply and Material Bundling | SUPPLY_CODE |
| 🔴 CRITICAL | BBL-009 | BBL-DIAG | Diagnostic Service Bundling | DIAGNOSTIC_COMPONENT |
| 🔴 CRITICAL | BBL-010 | BBL-ADMIN | Administrative Service Bundling | ADMINISTRATIVE_SERVICE |

### Fraud Tactics Summary (Sorted by Risk)
| Risk | Tactic ID | Tactic Name |
|------|-----------|-------------|
| 🔴 HIGH | BBL-FT001 | Modifier Bypass Attempt |
| 🔴 HIGH | BBL-FT002 | Date Splitting Scheme |
| 🔴 HIGH | BBL-FT003 | Provider Splitting Fraud |
| 🔴 HIGH | BBL-FT006 | Documentation Fabrication |
| 🔴 HIGH | BBL-FT008 | Phantom Service Creation |
| 🔴 HIGH | BBL-FT009 | Surgical Bundling Bypass |
| 🟡 MEDIUM | BBL-FT004 | Upcoding to Non-Bundle Codes |
| 🟡 MEDIUM | BBL-FT005 | Facility vs Professional Split |
| 🟡 MEDIUM | BBL-FT007 | State Exception Exploitation |
| 🟡 MEDIUM | BBL-FT010 | Pathology Component Unbundling |
| 🟡 MEDIUM | BBL-FT011 | Cardiology Monitoring Fraud |
| 🟡 MEDIUM | BBL-FT012 | G-Code Manipulation |
| 🟡 MEDIUM | BBL-FT013 | Radiology Component Splitting |
| 🟡 MEDIUM | BBL-FT015 | Cross-Plan Billing Scheme |
| 🟡 MEDIUM | BBL-FT016 | Retroactive Claim Manipulation |
| 🟡 MEDIUM | BBL-FT018 | Emergency Exception Fraud |
| 🟢 LOW | BBL-FT014 | Pulmonary Function Unbundling |
| 🟢 LOW | BBL-FT017 | Volume-Based Bundling Bypass |

---

## Attachments


---

*Generated by Pattern Discovery Agent on 2026-01-30 13:47:00*