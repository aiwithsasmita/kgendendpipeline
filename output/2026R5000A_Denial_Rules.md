# Assistant-at-Surgery Services Policy - Denial Rules & Fraud Tactics

**Policy Number:** 2026R5000A  
**Generated:** 2026-01-30 15:09  

---

## Policy Summary

UnitedHealthcare Individual Exchange policy for Assistant-at-Surgery services, covering reimbursement guidelines, eligible procedures, modifier requirements, and payment rates for physicians (16%) vs healthcare professionals (13.6%).

---

## Code Reference Tables

### Inline Codes (from policy text)
| Code | Type |
|------|------|
| 59510 | CPT |
| 59515 | CPT |
| 59618 | CPT |
| 59622 | CPT |


---

## DENIAL RULES

### CRITICAL SEVERITY - Must Implement
*These rules are explicitly stated as denial triggers in the policy text.*

---

### RULE AAS-001: Assistant-at-Surgery Eligible List Requirement
**Severity:** 🔴 CRITICAL

**1. Denial Code Description:**  
`AAS-NOT-ELIGIBLE` - Assistant-at-Surgery services are only reimbursable for procedures on the Assistant-at-Surgery Eligible List (CMS NPFS indicator '2'). Procedures not on this list will be denied.

**2. CPT/HCPCS Codes Required:**
| Codes | Source |
|-------|--------|

**3. Modifiers:**  
Must include assistant surgeon modifier (80, 81, 82, or AS)

**4. Other Codes/ICD:**  
N/A

**5. Denial Conditions:**
- CODE_NOT_ON_ELIGIBLE_LIST

**6. Detection Logic:**  
IF procedure_code NOT IN assistant_eligible_list THEN DENY

**7. Simulated Claims:**

| Claim | DOS | Code | Result |
|-------|-----|------|--------|
| CLM-001 | 2025-01-15 | 12345 | **DENIED: AAS-NOT-ELIGIBLE** |
| CLM-002 | 2025-01-15 | ELIGIBLE_CODE | **PAID** |

---

### RULE AAS-002: Missing Assistant Surgeon Modifier
**Severity:** 🔴 CRITICAL

**1. Denial Code Description:**  
`AAS-NO-MODIFIER` - Assistant-at-Surgery claims must include appropriate modifier (80, 81, 82 for physicians; AS for healthcare professionals). Claims without these modifiers will be denied.

**2. CPT/HCPCS Codes Required:**
| Codes | Source |
|-------|--------|

**3. Modifiers:**  
Required: 80, 81, 82 (physicians) or AS (healthcare professionals)

**4. Other Codes/ICD:**  
N/A

**5. Denial Conditions:**
- MISSING_ASSISTANT_MODIFIER

**6. Detection Logic:**  
IF modifier NOT IN ('80', '81', '82', 'AS') AND code IN assistant_eligible_list THEN DENY

**7. Simulated Claims:**

| Claim | DOS | Code | Result |
|-------|-----|------|--------|
| CLM-003 | 2025-01-15 | ELIGIBLE_CODE | **DENIED: AAS-NO-MODIFIER** |
| CLM-004 | 2025-01-15 | ELIGIBLE_CODE | **PAID** |

---

### RULE AAS-003: Multiple Assistant Surgeons Same Procedure
**Severity:** 🔴 CRITICAL

**1. Denial Code Description:**  
`AAS-MULTIPLE-ASSIST` - Only one Assistant-at-Surgery is reimbursable for each procedure. Multiple assistants for the same procedure will result in denial of subsequent claims.

**2. CPT/HCPCS Codes Required:**
| Codes | Source |
|-------|--------|

**3. Modifiers:**  
80, 81, 82, AS

**4. Other Codes/ICD:**  
N/A

**5. Denial Conditions:**
- SAME_PROCEDURE
- SAME_PATIENT
- SAME_DOS
- MULTIPLE_ASSISTANTS

**6. Detection Logic:**  
COUNT assistant_claims WHERE same_procedure AND same_patient AND same_dos > 1 THEN DENY subsequent

**7. Simulated Claims:**

| Claim | DOS | Code | Result |
|-------|-----|------|--------|
| CLM-005 | 2025-01-15 | 12345 | **PAID** |
| CLM-006 | 2025-01-15 | 12345 | **DENIED: AAS-MULTIPLE-ASSIST** |

---

### RULE AAS-004: Global Cesarean Section Codes
**Severity:** 🔴 CRITICAL

**1. Denial Code Description:**  
`AAS-GLOBAL-CESARIAN` - Global cesarean section CPT codes 59510, 59515, 59618, and 59622 submitted by Assistant-at-Surgery will not be reimbursed. Only non-global delivery codes are eligible.

**2. CPT/HCPCS Codes Required:**
| Codes | Source |
|-------|--------|
| 59510, 59515, 59618, 59622 | Inline (policy text) |

**3. Modifiers:**  
80, 81, 82, AS

**4. Other Codes/ICD:**  
N/A

**5. Denial Conditions:**
- GLOBAL_CESAREAN_CODE
- ASSISTANT_MODIFIER

**6. Detection Logic:**  
IF code IN ('59510', '59515', '59618', '59622') AND modifier IN ('80', '81', '82', 'AS') THEN DENY

**7. Simulated Claims:**

| Claim | DOS | Code | Result |
|-------|-----|------|--------|
| CLM-007 | 2025-01-15 | 59510 | **DENIED: AAS-GLOBAL-CESARIAN** |
| CLM-008 | 2025-01-15 | 59409 | **PAID** |

---

### RULE AAS-005: Surgical Technician Services
**Severity:** 🔴 CRITICAL

**1. Denial Code Description:**  
`AAS-SURG-TECH` - Surgical technicians cannot report modifier AS and their services are not separately reimbursable as they are included in facility reimbursement.

**2. CPT/HCPCS Codes Required:**
| Codes | Source |
|-------|--------|

**3. Modifiers:**  
AS when billed by surgical technician

**4. Other Codes/ICD:**  
Provider taxonomy/specialty codes for surgical technicians

**5. Denial Conditions:**
- SURGICAL_TECHNICIAN_PROVIDER
- MODIFIER_AS

**6. Detection Logic:**  
IF provider_type = 'SURGICAL_TECHNICIAN' AND modifier = 'AS' THEN DENY

**7. Simulated Claims:**

| Claim | DOS | Code | Result |
|-------|-----|------|--------|
| CLM-009 | 2025-01-15 | 12345 | **DENIED: AAS-SURG-TECH** |
| CLM-010 | 2025-01-15 | 12345 | **PAID** |

---

### RULE AAS-006: Same Provider Primary and Assistant
**Severity:** 🔴 CRITICAL

**1. Denial Code Description:**  
`AAS-SAME-PROVIDER` - The same individual physician or healthcare professional cannot bill as both primary surgeon and assistant surgeon for the same procedure using the same Tax ID.

**2. CPT/HCPCS Codes Required:**
| Codes | Source |
|-------|--------|

**3. Modifiers:**  
80, 81, 82, AS vs no modifier (primary)

**4. Other Codes/ICD:**  
N/A

**5. Denial Conditions:**
- SAME_PROVIDER_NPI
- SAME_TAX_ID
- SAME_PROCEDURE
- SAME_DOS

**6. Detection Logic:**  
IF same_npi AND same_tax_id AND same_procedure AND same_dos AND (primary_claim AND assistant_claim) THEN DENY assistant

**7. Simulated Claims:**

| Claim | DOS | Code | Result |
|-------|-----|------|--------|
| CLM-011 | 2025-01-15 | 12345 | **PAID** |
| CLM-012 | 2025-01-15 | 12345 | **DENIED: AAS-SAME-PROVIDER** |

---

### RULE AAS-007: Incorrect Modifier for Provider Type
**Severity:** 🔴 CRITICAL

**1. Denial Code Description:**  
`AAS-WRONG-MODIFIER` - Physicians (MD/DO) must use modifiers 80, 81, or 82. Healthcare professionals (PA, RN, NP) must use modifier AS. Incorrect modifier for provider type will be denied.

**2. CPT/HCPCS Codes Required:**
| Codes | Source |
|-------|--------|

**3. Modifiers:**  
80, 81, 82 (physicians only), AS (healthcare professionals only)

**4. Other Codes/ICD:**  
Provider taxonomy/degree codes

**5. Denial Conditions:**
- PROVIDER_TYPE_MODIFIER_MISMATCH

**6. Detection Logic:**  
IF (provider_type = 'MD/DO' AND modifier = 'AS') OR (provider_type = 'PA/RN/NP' AND modifier IN ('80','81','82')) THEN DENY

**7. Simulated Claims:**

| Claim | DOS | Code | Result |
|-------|-----|------|--------|
| CLM-013 | 2025-01-15 | 12345 | **DENIED: AAS-WRONG-MODIFIER** |
| CLM-014 | 2025-01-15 | 12345 | **DENIED: AAS-WRONG-MODIFIER** |

---

### RULE AAS-008: Nevada State Exclusion
**Severity:** 🔴 CRITICAL

**1. Denial Code Description:**  
`AAS-NEVADA-EXCL` - This reimbursement policy does not apply to Individual Exchange benefit plans in Nevada. Claims from Nevada will be processed under different guidelines.

**2. CPT/HCPCS Codes Required:**
| Codes | Source |
|-------|--------|

**3. Modifiers:**  
80, 81, 82, AS

**4. Other Codes/ICD:**  
N/A

**5. Denial Conditions:**
- NEVADA_STATE

**6. Detection Logic:**  
IF service_state = 'NV' THEN process_under_different_policy

**7. Simulated Claims:**

| Claim | DOS | Code | Result |
|-------|-----|------|--------|
| CLM-015 | 2025-01-15 | 12345 | **PROCESSED_DIFFERENTLY** |
| CLM-016 | 2025-01-15 | 12345 | **PAID** |

---

### RULE AAS-009: Non-CMS 1500 Form Submission
**Severity:** 🔴 CRITICAL

**1. Denial Code Description:**  
`AAS-WRONG-FORM` - Assistant-at-Surgery services must be reported using CMS-1500 form or electronic equivalent. Other claim forms will be denied.

**2. CPT/HCPCS Codes Required:**
| Codes | Source |
|-------|--------|

**3. Modifiers:**  
80, 81, 82, AS

**4. Other Codes/ICD:**  
N/A

**5. Denial Conditions:**
- NON_CMS1500_FORM

**6. Detection Logic:**  
IF claim_form_type != 'CMS1500' AND claim_form_type != 'ELECTRONIC_EQUIVALENT' THEN DENY

**7. Simulated Claims:**

| Claim | DOS | Code | Result |
|-------|-----|------|--------|
| CLM-017 | 2025-01-15 | 12345 | **DENIED: AAS-WRONG-FORM** |
| CLM-018 | 2025-01-15 | 12345 | **PAID** |

---

### RULE AAS-010: Multiple Procedure Reduction Application
**Severity:** 🔴 CRITICAL

**1. Denial Code Description:**  
`AAS-MULTI-PROC-RED` - When Assistant Surgeon submits multiple procedure codes, multiple procedure reductions will apply to subsequent procedures, reducing reimbursement.

**2. CPT/HCPCS Codes Required:**
| Codes | Source |
|-------|--------|

**3. Modifiers:**  
80, 81, 82, AS

**4. Other Codes/ICD:**  
N/A

**5. Denial Conditions:**
- MULTIPLE_PROCEDURES
- SAME_DOS
- ASSISTANT_MODIFIER

**6. Detection Logic:**  
IF COUNT(procedures) > 1 AND same_dos AND assistant_modifier THEN APPLY_REDUCTION_TO_SUBSEQUENT

**7. Simulated Claims:**

| Claim | DOS | Code | Result |
|-------|-----|------|--------|
| CLM-019 | 2025-01-15 | 12345 | **PAID_FULL** |
| CLM-020 | 2025-01-15 | 12346 | **PAID_REDUCED** |

---

### RULE AAS-011: Teaching Hospital Exception Denial
**Severity:** 🔴 CRITICAL

**1. Denial Code Description:**  
`AAS-NO-TEACHING-EXCEP` - No exceptions are made for teaching hospitals or hospital bylaws requiring assistant attendance. Claims will be denied if not meeting standard eligibility criteria.

**2. CPT/HCPCS Codes Required:**
| Codes | Source |
|-------|--------|

**3. Modifiers:**  
80, 81, 82, AS

**4. Other Codes/ICD:**  
N/A

**5. Denial Conditions:**
- TEACHING_HOSPITAL_EXCEPTION_REQUEST

**6. Detection Logic:**  
IF teaching_hospital_exception_requested AND code NOT IN eligible_list THEN DENY

**7. Simulated Claims:**

| Claim | DOS | Code | Result |
|-------|-----|------|--------|
| CLM-021 | 2025-01-15 | INELIGIBLE_CODE | **DENIED: AAS-NO-TEACHING-EXCEP** |
| CLM-022 | 2025-01-15 | ELIGIBLE_CODE | **PAID** |

---

### RULE AAS-012: Identical Procedure Code Requirement
**Severity:** 🔴 CRITICAL

**1. Denial Code Description:**  
`AAS-NON-IDENTICAL-CODE` - Assistant-at-Surgery must submit identical procedure code(s) as the primary surgeon. Different codes will be denied.

**2. CPT/HCPCS Codes Required:**
| Codes | Source |
|-------|--------|

**3. Modifiers:**  
80, 81, 82, AS

**4. Other Codes/ICD:**  
N/A

**5. Denial Conditions:**
- NON_IDENTICAL_PROCEDURE_CODE
- SAME_PATIENT
- SAME_DOS

**6. Detection Logic:**  
IF assistant_code != primary_surgeon_code AND same_patient AND same_dos THEN DENY

**7. Simulated Claims:**

| Claim | DOS | Code | Result |
|-------|-----|------|--------|
| CLM-023 | 2025-01-15 | 12345 | **PAID** |
| CLM-024 | 2025-01-15 | 12346 | **DENIED: AAS-NON-IDENTICAL-CODE** |


---

## FRAUD TACTICS / EXPLOITATION PATTERNS

### HIGH RISK - Priority Detection
*These tactics have significant financial impact and should be prioritized for detection.*

---

### TACTIC AAS-FT001: Billing Ineligible Procedures as Eligible
**Risk Level:** 🔴 HIGH RISK

**1. Description:**  
Provider bills assistant services for procedures not on the eligible list by using codes from the eligible list instead of the actual procedure performed.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|

**3. Modifiers Misused:**  
80, 81, 82, AS

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Provider performs ineligible procedure but bills using similar eligible procedure code to obtain reimbursement for assistant services.

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F1 | ELIGIBLE_CODE | Assistant services for complex procedure | Bill eligible code for ineligible procedure |

---

### TACTIC AAS-FT002: Multiple Assistant Billing Across Providers
**Risk Level:** 🔴 HIGH RISK

**1. Description:**  
Provider circumvents single assistant rule by billing multiple assistants using different NPIs or TINs for the same procedure.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|

**3. Modifiers Misused:**  
80, 81, 82, AS

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Use different provider identifiers to make multiple assistant claims appear as separate, legitimate services.

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F2A | 12345 | Primary assistant | First of multiple assistants |
| CLM-F2B | 12345 | Secondary assistant | Second assistant same procedure |

---

### TACTIC AAS-FT003: Global Cesarean Code Substitution
**Risk Level:** 🔴 HIGH RISK

**1. Description:**  
Provider bills global cesarean codes (59510, 59515, 59618, 59622) without assistant modifier, then separately bills delivery-only code with assistant modifier.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|
| 59510, 59515, 59618, 59622 | Inline |

**3. Modifiers Misused:**  
80, 81, 82, AS

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Double-bill cesarean services by using both global and delivery-only codes to maximize reimbursement.

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F3A | 59510 | Primary cesarean | Global service |
| CLM-F3B | 59409 | Assistant for delivery | Double billing same service |

---

### TACTIC AAS-FT004: Surgical Technician Credential Misrepresentation
**Risk Level:** 🔴 HIGH RISK

**1. Description:**  
Surgical technicians bill using modifier AS by misrepresenting credentials as PA, RN, or NP to obtain separate reimbursement.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|

**3. Modifiers Misused:**  
AS

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Falsify provider credentials or use borrowed credentials to bill for services that should be included in facility payment.

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F4 | 12345 | PA assistant services | Surgical tech billing as PA |

---

### TACTIC AAS-FT005: Same Provider Primary/Assistant Split Billing
**Risk Level:** 🔴 HIGH RISK

**1. Description:**  
Same provider bills primary procedure under one NPI and assistant services under different NPI within same practice to circumvent same-provider restriction.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|

**3. Modifiers Misused:**  
80, 81, 82, AS

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Use multiple NPIs within same practice or manipulate Tax ID reporting to make same provider appear as different providers.

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F5A | 12345 | Primary surgeon | Same doctor |
| CLM-F5B | 12345 | Assistant surgeon | Same doctor different NPI |

---

### TACTIC AAS-FT007: Date Manipulation for Multiple Assistants
**Risk Level:** 🔴 HIGH RISK

**1. Description:**  
Provider splits same surgical procedure across multiple dates to bill multiple assistant services that actually occurred on same day.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|

**3. Modifiers Misused:**  
80, 81, 82, AS

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Manipulate dates of service to make single procedure appear as multiple procedures requiring multiple assistants.

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F7A | 12345 | First assistant | Same day procedure |
| CLM-F7B | 12345 | Second day assistant | Same procedure backdated |

---

### TACTIC AAS-FT009: Phantom Assistant Services
**Risk Level:** 🔴 HIGH RISK

**1. Description:**  
Provider bills for assistant services when no assistant was actually present during the procedure.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|

**3. Modifiers Misused:**  
80, 81, 82, AS

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Create false documentation of assistant presence and services to obtain additional reimbursement.

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F9 | 12345 | Assistant surgeon services | No assistant present |

---

### TACTIC AAS-FT010: Procedure Code Upcoding
**Risk Level:** 🔴 HIGH RISK

**1. Description:**  
Provider bills higher complexity procedure codes that are on eligible list instead of actual simpler procedures performed.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|

**3. Modifiers Misused:**  
80, 81, 82, AS

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Upcode to more complex procedures that justify assistant services and higher reimbursement rates.

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F10 | COMPLEX_ELIGIBLE_CODE | Complex procedure requiring assistant | Simple procedure upcoded |

---

### TACTIC AAS-FT013: Non-Identical Code Billing
**Risk Level:** 🔴 HIGH RISK

**1. Description:**  
Assistant bills different procedure codes than primary surgeon while claiming to assist on same procedure to maximize reimbursement.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|

**3. Modifiers Misused:**  
80, 81, 82, AS

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Bill higher-paying procedure codes for assistant while primary surgeon bills actual procedure performed.

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F13A | 12345 | Primary procedure | Actual procedure |
| CLM-F13B | 54321 | Assistant services | Higher paying code |

---

### TACTIC AAS-FT015: Credential Borrowing Scheme
**Risk Level:** 🔴 HIGH RISK

**1. Description:**  
Unqualified individuals use legitimate provider credentials to bill assistant services they are not authorized to perform.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|

**3. Modifiers Misused:**  
80, 81, 82, AS

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Use stolen or borrowed NPI numbers and credentials to bill for services performed by unqualified personnel.

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F15 | 12345 | Qualified assistant services | Unqualified person using borrowed credentials |

---

### TACTIC AAS-FT017: Facility vs Professional Billing Confusion
**Risk Level:** 🔴 HIGH RISK

**1. Description:**  
Provider bills assistant services on both facility and professional claims to obtain duplicate payments for same service.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|

**3. Modifiers Misused:**  
80, 81, 82, AS

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Exploit differences between facility and professional billing to obtain payments from both sources.

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F17A | 12345 | Facility assistant | First payment |
| CLM-F17B | 12345 | Professional assistant | Duplicate payment |

---

### TACTIC AAS-FT019: Emergency Override Fraud
**Risk Level:** 🔴 HIGH RISK

**1. Description:**  
Provider falsely claims emergency situations requiring multiple assistants or ineligible procedures to override normal policy restrictions.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|

**3. Modifiers Misused:**  
80, 81, 82, AS

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Create false emergency documentation to justify billing practices that would normally be denied.

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F19 | INELIGIBLE_CODE | Emergency requiring assistant | False emergency claim |

---

### TACTIC AAS-FT020: Patient Identity Manipulation
**Risk Level:** 🔴 HIGH RISK

**1. Description:**  
Provider uses different patient identifiers to make single procedure appear as multiple procedures requiring separate assistant services.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|

**3. Modifiers Misused:**  
80, 81, 82, AS

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Manipulate patient demographics or member IDs to circumvent single assistant per procedure restrictions.

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F20A | 12345 | Patient A assistant | Same patient |
| CLM-F20B | 12345 | Patient B assistant | Same patient different ID |

---

### MEDIUM RISK - Standard Detection
*These tactics should be monitored as part of routine fraud detection.*

---

### TACTIC AAS-FT006: Modifier Manipulation for Higher Reimbursement
**Risk Level:** 🟡 MEDIUM RISK

**1. Description:**  
Healthcare professionals use physician modifiers (80, 81, 82) instead of AS to obtain higher reimbursement rate (16% vs 13.6%).

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|

**3. Modifiers Misused:**  
80, 81, 82

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Misrepresent provider type or use incorrect modifiers to obtain physician-level reimbursement rates.

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F6 | 12345 | Physician assistant services | Higher reimbursement rate |

---

### TACTIC AAS-FT008: Teaching Hospital Exception Fraud
**Risk Level:** 🟡 MEDIUM RISK

**1. Description:**  
Provider falsely claims teaching hospital bylaws require assistant for ineligible procedures to justify billing assistant services.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|

**3. Modifiers Misused:**  
80, 81, 82, AS

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Create false documentation of hospital bylaws or teaching requirements to justify billing ineligible assistant services.

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F8 | INELIGIBLE_CODE | Teaching hospital bylaw requirement | Bill ineligible service |

---

### TACTIC AAS-FT011: Cross-State Billing Manipulation
**Risk Level:** 🟡 MEDIUM RISK

**1. Description:**  
Provider manipulates service location to avoid Nevada exclusion or to take advantage of different state policies.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|

**3. Modifiers Misused:**  
80, 81, 82, AS

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Falsify service location or use multiple addresses to optimize reimbursement under different state policies.

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F11 | 12345 | California service | Nevada service reported as California |

---

### TACTIC AAS-FT012: Multiple Procedure Bundling Avoidance
**Risk Level:** 🟡 MEDIUM RISK

**1. Description:**  
Provider splits related procedures across different dates or providers to avoid multiple procedure reductions on assistant services.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|

**3. Modifiers Misused:**  
80, 81, 82, AS

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Manipulate timing or provider assignments to make bundled procedures appear separate to avoid payment reductions.

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F12A | 12345 | First procedure assistant | Avoid bundling |
| CLM-F12B | 12346 | Second procedure assistant | Same session split |

---

### TACTIC AAS-FT014: Form Type Manipulation
**Risk Level:** 🟡 MEDIUM RISK

**1. Description:**  
Provider submits assistant claims on inappropriate forms (UB-04) then resubmits on CMS-1500 to create duplicate payments or avoid detection.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|

**3. Modifiers Misused:**  
80, 81, 82, AS

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Use form type differences to create confusion in claims processing and potentially obtain duplicate payments.

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F14A | 12345 | Facility claim | First submission |
| CLM-F14B | 12345 | Professional claim | Duplicate submission |

---

### TACTIC AAS-FT016: Retroactive Modifier Addition
**Risk Level:** 🟡 MEDIUM RISK

**1. Description:**  
Provider initially bills procedure without assistant modifier, then adds assistant modifier in subsequent claim to obtain additional payment.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|

**3. Modifiers Misused:**  
80, 81, 82, AS

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Submit corrected claims with assistant modifiers added to previously paid primary procedure claims.

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F16A | 12345 | Primary procedure | Initial claim |
| CLM-F16B | 12345 | Corrected claim with assistant | Add assistant payment |

---

### TACTIC AAS-FT018: Modifier Stacking Scheme
**Risk Level:** 🟡 MEDIUM RISK

**1. Description:**  
Provider uses multiple assistant modifiers on same claim or combines assistant modifiers with other modifiers inappropriately to increase payment.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|

**3. Modifiers Misused:**  
80, 81, 82, AS, 59, XE

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Stack modifiers to confuse claims processing systems and potentially obtain higher or multiple payments.

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F18 | 12345 | Multiple assistant roles | Modifier stacking for higher payment |


---

## Summary Tables

### Denial Rules Summary (Sorted by Severity)
| Severity | Rule ID | Denial Code | Description | Key Condition |
|----------|---------|-------------|-------------|---------------|
| 🔴 CRITICAL | AAS-001 | AAS-NOT-ELIGIBLE | Assistant-at-Surgery Eligible List ... | CODE_NOT_ON_ELIGIBLE_LIST |
| 🔴 CRITICAL | AAS-002 | AAS-NO-MODIFIER | Missing Assistant Surgeon Modifier | MISSING_ASSISTANT_MODIFIER |
| 🔴 CRITICAL | AAS-003 | AAS-MULTIPLE-ASSIST | Multiple Assistant Surgeons Same Pr... | SAME_PROCEDURE |
| 🔴 CRITICAL | AAS-004 | AAS-GLOBAL-CESARIAN | Global Cesarean Section Codes | GLOBAL_CESAREAN_CODE |
| 🔴 CRITICAL | AAS-005 | AAS-SURG-TECH | Surgical Technician Services | SURGICAL_TECHNICIAN_PROVIDER |
| 🔴 CRITICAL | AAS-006 | AAS-SAME-PROVIDER | Same Provider Primary and Assistant | SAME_PROVIDER_NPI |
| 🔴 CRITICAL | AAS-007 | AAS-WRONG-MODIFIER | Incorrect Modifier for Provider Typ... | PROVIDER_TYPE_MODIFIER_MISMATCH |
| 🔴 CRITICAL | AAS-008 | AAS-NEVADA-EXCL | Nevada State Exclusion | NEVADA_STATE |
| 🔴 CRITICAL | AAS-009 | AAS-WRONG-FORM | Non-CMS 1500 Form Submission | NON_CMS1500_FORM |
| 🔴 CRITICAL | AAS-010 | AAS-MULTI-PROC-RED | Multiple Procedure Reduction Applic... | MULTIPLE_PROCEDURES |
| 🔴 CRITICAL | AAS-011 | AAS-NO-TEACHING-EXCEP | Teaching Hospital Exception Denial | TEACHING_HOSPITAL_EXCEPTION_REQUEST |
| 🔴 CRITICAL | AAS-012 | AAS-NON-IDENTICAL-CODE | Identical Procedure Code Requiremen... | NON_IDENTICAL_PROCEDURE_CODE |

### Fraud Tactics Summary (Sorted by Risk)
| Risk | Tactic ID | Tactic Name |
|------|-----------|-------------|
| 🔴 HIGH | AAS-FT001 | Billing Ineligible Procedures as Eligible |
| 🔴 HIGH | AAS-FT002 | Multiple Assistant Billing Across Providers |
| 🔴 HIGH | AAS-FT003 | Global Cesarean Code Substitution |
| 🔴 HIGH | AAS-FT004 | Surgical Technician Credential Misrepresentat... |
| 🔴 HIGH | AAS-FT005 | Same Provider Primary/Assistant Split Billing |
| 🔴 HIGH | AAS-FT007 | Date Manipulation for Multiple Assistants |
| 🔴 HIGH | AAS-FT009 | Phantom Assistant Services |
| 🔴 HIGH | AAS-FT010 | Procedure Code Upcoding |
| 🔴 HIGH | AAS-FT013 | Non-Identical Code Billing |
| 🔴 HIGH | AAS-FT015 | Credential Borrowing Scheme |
| 🔴 HIGH | AAS-FT017 | Facility vs Professional Billing Confusion |
| 🔴 HIGH | AAS-FT019 | Emergency Override Fraud |
| 🔴 HIGH | AAS-FT020 | Patient Identity Manipulation |
| 🟡 MEDIUM | AAS-FT006 | Modifier Manipulation for Higher Reimbursemen... |
| 🟡 MEDIUM | AAS-FT008 | Teaching Hospital Exception Fraud |
| 🟡 MEDIUM | AAS-FT011 | Cross-State Billing Manipulation |
| 🟡 MEDIUM | AAS-FT012 | Multiple Procedure Bundling Avoidance |
| 🟡 MEDIUM | AAS-FT014 | Form Type Manipulation |
| 🟡 MEDIUM | AAS-FT016 | Retroactive Modifier Addition |
| 🟡 MEDIUM | AAS-FT018 | Modifier Stacking Scheme |

---

## Attachments


---

*Generated by Pattern Discovery Agent on 2026-01-30 15:09:21*