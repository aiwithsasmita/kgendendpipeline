# Ambulance Policy - Denial Rules & Fraud Tactics

**Policy Number:** 2026R0123A  
**Generated:** 2026-01-30 11:55  

---

## Policy Summary

UnitedHealthcare ambulance reimbursement policy covering provider eligibility, origin/destination modifiers, bundled services, inpatient overlap restrictions, and ALS2 level requirements for ambulance transportation services.

---

## Code Reference Tables

### Inline Codes (from policy text)
| Code | Type |
|------|------|
| A0021 | HCPCS |
| A0100 | HCPCS |
| A0200 | HCPCS |
| A0225 | HCPCS |
| A0380 | HCPCS |
| A0390 | HCPCS |
| A0420 | HCPCS |
| A0425 | HCPCS |
| A0426 | HCPCS |
| A0427 | HCPCS |
| A0428 | HCPCS |
| A0429 | HCPCS |
| A0430 | HCPCS |
| A0431 | HCPCS |
| A0432 | HCPCS |
| A0433 | HCPCS |
| A0434 | HCPCS |
| A0435 | HCPCS |
| A0436 | HCPCS |
| A0888 | HCPCS |
| A0998 | HCPCS |
| A0999 | HCPCS |
| A1000 | HCPCS |

### Ambulance Bundled Codes List
*Source: [kg\attachments\2026R0123A\ambulance_bundled_codes_list.csv](kg\attachments\2026R0123A\ambulance_bundled_codes_list.csv)*

| Code | Type |
|------|------|
| E0424 | HCPCS |
| E0431 | HCPCS |
| E0434 | HCPCS |


---

## DENIAL RULES

### CRITICAL SEVERITY - Must Implement
*These rules are explicitly stated as denial triggers in the policy text.*

---

### RULE AMB-001: Non-Ambulance Supplier Restriction
**Severity:** 🔴 CRITICAL

**1. Denial Code Description:**  
`AMB-PROV-INELIG` - Only Ambulance Suppliers are eligible for reimbursement of ambulance services. Non-Ambulance Suppliers (e.g., emergency room physicians) will be denied for ambulance codes.

**2. CPT/HCPCS Codes Required:**
| Codes | Source |
|-------|--------|
| A0021, A0225, A0380, A0390, A0420, A0425, A0426, A0427, A0428, A0429... | Inline (policy text) |

**3. Modifiers:**  
N/A - Provider specialty restriction

**4. Other Codes/ICD:**  
N/A

**5. Denial Conditions:**
- NON_AMBULANCE_PROVIDER

**6. Detection Logic:**  
IF provider_specialty != 'Ambulance Supplier' AND code IN ambulance_transport_codes THEN DENY

**7. Simulated Claims:**

| Claim | DOS | Code | Result |
|-------|-----|------|--------|
| CLM-001 | 2025-01-15 | A0427 | **DENIED: AMB-PROV-INELIG** |
| CLM-002 | 2025-01-15 | A0427 | **PAID** |

---

### RULE AMB-002: Missing Origin/Destination Modifier
**Severity:** 🔴 CRITICAL

**1. Denial Code Description:**  
`AMB-MOD-MISSING` - Ambulance transportation services must include a valid two-digit origin/destination modifier. Claims without valid modifiers will be denied.

**2. CPT/HCPCS Codes Required:**
| Codes | Source |
|-------|--------|
| A0021, A0225, A0380, A0390, A0420, A0425, A0426, A0427, A0428, A0429... | Inline (policy text) |

**3. Modifiers:**  
Required: Valid two-digit combinations from approved list (DD, DE, DG, DH, etc.)

**4. Other Codes/ICD:**  
N/A

**5. Denial Conditions:**
- MISSING_MODIFIER
- INVALID_MODIFIER

**6. Detection Logic:**  
IF code IN ambulance_transport_codes AND modifier NOT IN valid_ambulance_modifiers THEN DENY

**7. Simulated Claims:**

| Claim | DOS | Code | Result |
|-------|-----|------|--------|
| CLM-003 | 2025-01-15 | A0427 | **DENIED: AMB-MOD-MISSING** |
| CLM-004 | 2025-01-15 | A0427 | **PAID** |

---

### RULE AMB-003: Invalid X Modifier Position
**Severity:** 🔴 CRITICAL

**1. Denial Code Description:**  
`AMB-MOD-X-POS` - When 'X' (Intermediate stop) is present in modifier, it must be in second position. If 'X' is in first position, claim will be denied.

**2. CPT/HCPCS Codes Required:**
| Codes | Source |
|-------|--------|
| A0021, A0225, A0380, A0390, A0420, A0425, A0426, A0427, A0428, A0429... | Inline (policy text) |

**3. Modifiers:**  
X must be in second position (e.g., RX, HX, SX). XR, XH, XS are invalid.

**4. Other Codes/ICD:**  
N/A

**5. Denial Conditions:**
- X_FIRST_POSITION

**6. Detection Logic:**  
IF code IN ambulance_transport_codes AND modifier[0] = 'X' THEN DENY

**7. Simulated Claims:**

| Claim | DOS | Code | Result |
|-------|-----|------|--------|
| CLM-005 | 2025-01-15 | A0427 | **DENIED: AMB-MOD-X-POS** |
| CLM-006 | 2025-01-15 | A0427 | **PAID** |

---

### RULE AMB-004: Bundled Services Same Day Same Provider
**Severity:** 🔴 CRITICAL

**1. Denial Code Description:**  
`AMB-BUNDLE-SAME` - Codes on Ambulance Bundled Codes list will not be reimbursed when provided by Same Ambulance Supplier for same patient on same date as ambulance transport.

**2. CPT/HCPCS Codes Required:**
| Codes | Source |
|-------|--------|
| A0021, A0225, A0380, A0390, A0420, A0425, A0426, A0427, A0428, A0429... | Inline (policy text) |
| E0424, E0431, E0434 | [Ambulance Bundled Codes List](kg\attachments\2026R0123A\ambulance_bundled_codes_list.csv) |

**3. Modifiers:**  
N/A - Bundling edit

**4. Other Codes/ICD:**  
Bundled codes from attachment

**5. Denial Conditions:**
- SAME_DAY
- SAME_PATIENT
- SAME_AMBULANCE_SUPPLIER

**6. Detection Logic:**  
IF bundled_code AND ambulance_transport_code ON same_date AND same_patient AND same_TIN THEN DENY bundled_code

**7. Simulated Claims:**

| Claim | DOS | Code | Result |
|-------|-----|------|--------|
| CLM-007 | 2025-01-15 | A0427 | **PAID** |
| CLM-008 | 2025-01-15 | E0424 | **DENIED: AMB-BUNDLE-SAME** |

---

### RULE AMB-005: Inpatient Overlap HH/DH/HD Modifiers
**Severity:** 🔴 CRITICAL

**1. Denial Code Description:**  
`AMB-INPT-OVERLAP` - Ambulance services with modifiers HH, DH, or HD will not be reimbursed if dates overlap with inpatient stay (excluding admit/discharge dates).

**2. CPT/HCPCS Codes Required:**
| Codes | Source |
|-------|--------|
| A0021, A0225, A0380, A0390, A0420, A0425, A0426, A0427, A0428, A0429... | Inline (policy text) |

**3. Modifiers:**  
HH (Hospital to Hospital), DH (Diagnostic site to Hospital), HD (Hospital to Diagnostic site)

**4. Other Codes/ICD:**  
Inpatient admission/discharge dates

**5. Denial Conditions:**
- INPATIENT_OVERLAP
- FACILITY_TO_FACILITY

**6. Detection Logic:**  
IF modifier IN ['HH','DH','HD'] AND service_date BETWEEN (admit_date + 1) AND (discharge_date - 1) THEN DENY

**7. Simulated Claims:**

| Claim | DOS | Code | Result |
|-------|-----|------|--------|
| CLM-009 | 2025-01-16 | A0427 | **DENIED: AMB-INPT-OVERLAP** |
| CLM-010 | 2025-01-15 | A0427 | **PAID** |

---

### RULE AMB-006: ALS2 Insufficient Medication Administrations
**Severity:** 🔴 CRITICAL

**1. Denial Code Description:**  
`AMB-ALS2-MED-COUNT` - ALS2 requires at least three separate medication administrations (excluding crystalloid fluids) OR one qualifying ALS2 procedure. Claims not meeting criteria will be denied.

**2. CPT/HCPCS Codes Required:**
| Codes | Source |
|-------|--------|
| A0432 | Inline (policy text) |

**3. Modifiers:**  
N/A

**4. Other Codes/ICD:**  
Documentation of medication administrations or ALS2 procedures

**5. Denial Conditions:**
- INSUFFICIENT_MEDICATIONS
- NO_ALS2_PROCEDURE

**6. Detection Logic:**  
IF code = A0432 AND (medication_count < 3 AND als2_procedure = false) THEN DENY

**7. Simulated Claims:**

| Claim | DOS | Code | Result |
|-------|-----|------|--------|
| CLM-011 | 2025-01-15 | A0432 | **DENIED: AMB-ALS2-MED-COUNT** |
| CLM-012 | 2025-01-15 | A0432 | **PAID** |

---

### RULE AMB-008: ALS2 Missing Required Procedure
**Severity:** 🔴 CRITICAL

**1. Denial Code Description:**  
`AMB-ALS2-NO-PROC` - ALS2 without sufficient medications must include one of seven qualifying procedures: manual defibrillation, endotracheal intubation, central venous line, cardiac pacing, chest decompression, surgical airway, or intraosseous line.

**2. CPT/HCPCS Codes Required:**
| Codes | Source |
|-------|--------|
| A0432 | Inline (policy text) |

**3. Modifiers:**  
N/A

**4. Other Codes/ICD:**  
Documentation of ALS2 procedures

**5. Denial Conditions:**
- NO_QUALIFYING_PROCEDURE

**6. Detection Logic:**  
IF code = A0432 AND medication_count < 3 AND als2_procedure NOT IN ['defibrillation','intubation','central_line','pacing','chest_decompression','surgical_airway','intraosseous'] THEN DENY

**7. Simulated Claims:**

| Claim | DOS | Code | Result |
|-------|-----|------|--------|
| CLM-015 | 2025-01-15 | A0432 | **DENIED: AMB-ALS2-NO-PROC** |
| CLM-016 | 2025-01-15 | A0432 | **PAID** |

---

### RULE AMB-009: Invalid Modifier Combination
**Severity:** 🔴 CRITICAL

**1. Denial Code Description:**  
`AMB-MOD-INVALID` - Only specific two-digit combinations from the approved modifier list are valid. Invalid combinations will be denied.

**2. CPT/HCPCS Codes Required:**
| Codes | Source |
|-------|--------|
| A0021, A0225, A0380, A0390, A0420, A0425, A0426, A0427, A0428, A0429... | Inline (policy text) |

**3. Modifiers:**  
Must be from approved list: DD, DE, DG, DH, DI, DJ, DN, DP, DR, DS, DX, ED, EE, etc.

**4. Other Codes/ICD:**  
N/A

**5. Denial Conditions:**
- INVALID_COMBINATION

**6. Detection Logic:**  
IF code IN ambulance_codes AND modifier NOT IN approved_combinations THEN DENY

**7. Simulated Claims:**

| Claim | DOS | Code | Result |
|-------|-----|------|--------|
| CLM-017 | 2025-01-15 | A0427 | **DENIED: AMB-MOD-INVALID** |
| CLM-018 | 2025-01-15 | A0427 | **PAID** |

---

### RULE AMB-010: Physician Ambulance Code Restriction
**Severity:** 🔴 CRITICAL

**1. Denial Code Description:**  
`AMB-PHYS-RESTRICT` - Physicians riding in ambulance should report non-ambulance service codes (e.g., CPR 92950) rather than ambulance transportation codes.

**2. CPT/HCPCS Codes Required:**
| Codes | Source |
|-------|--------|
| A0021, A0225, A0380, A0390, A0420, A0425, A0426, A0427, A0428, A0429... | Inline (policy text) |

**3. Modifiers:**  
N/A

**4. Other Codes/ICD:**  
Physician specialty codes

**5. Denial Conditions:**
- PHYSICIAN_PROVIDER

**6. Detection Logic:**  
IF provider_specialty = 'Physician' AND code IN ambulance_codes THEN DENY

**7. Simulated Claims:**

| Claim | DOS | Code | Result |
|-------|-----|------|--------|
| CLM-019 | 2025-01-15 | A0427 | **DENIED: AMB-PHYS-RESTRICT** |
| CLM-020 | 2025-01-15 | 92950 | **PAID** |

---

### RULE AMB-012: ALS1 Missing Assessment or Intervention
**Severity:** 🔴 CRITICAL

**1. Denial Code Description:**  
`AMB-ALS1-CRITERIA` - ALS1 requires either an ALS Assessment or at least one ALS Intervention. Claims without documentation will be denied.

**2. CPT/HCPCS Codes Required:**
| Codes | Source |
|-------|--------|
| A0431 | Inline (policy text) |

**3. Modifiers:**  
N/A

**4. Other Codes/ICD:**  
Documentation of ALS assessment or intervention

**5. Denial Conditions:**
- NO_ALS_ASSESSMENT
- NO_ALS_INTERVENTION

**6. Detection Logic:**  
IF code = A0431 AND (als_assessment = false AND als_intervention = false) THEN DENY

**7. Simulated Claims:**

| Claim | DOS | Code | Result |
|-------|-----|------|--------|
| CLM-023 | 2025-01-15 | A0431 | **DENIED: AMB-ALS1-CRITERIA** |
| CLM-024 | 2025-01-15 | A0431 | **PAID** |

---

### RULE AMB-015: Invalid Code Range
**Severity:** 🔴 CRITICAL

**1. Denial Code Description:**  
`AMB-CODE-RANGE` - Only codes A0021 and A0225-A0999 are valid ambulance transportation codes. Other codes in A-series will be denied for ambulance services.

**2. CPT/HCPCS Codes Required:**
| Codes | Source |
|-------|--------|
| A0021, A0225, A0380, A0390, A0420, A0425, A0426, A0427, A0428, A0429... | Inline (policy text) |

**3. Modifiers:**  
N/A

**4. Other Codes/ICD:**  
Invalid A-codes (A0022-A0224, A1000+)

**5. Denial Conditions:**
- INVALID_CODE_RANGE

**6. Detection Logic:**  
IF provider_specialty = 'Ambulance' AND code LIKE 'A%' AND code NOT IN valid_ambulance_codes THEN DENY

**7. Simulated Claims:**

| Claim | DOS | Code | Result |
|-------|-----|------|--------|
| CLM-029 | 2025-01-15 | A0100 | **DENIED: AMB-CODE-RANGE** |
| CLM-030 | 2025-01-15 | A0427 | **PAID** |

---

### MEDIUM SEVERITY - Should Implement
*These rules are derived from policy requirements and definitions.*

---

### RULE AMB-007: ALS2 Invalid Crystalloid Fluid Count
**Severity:** 🟡 MEDIUM

**1. Denial Code Description:**  
`AMB-ALS2-CRYSTAL` - For ALS2 medication count requirement, crystalloid fluids are excluded from the three medication administration count.

**2. CPT/HCPCS Codes Required:**
| Codes | Source |
|-------|--------|
| A0432 | Inline (policy text) |

**3. Modifiers:**  
N/A

**4. Other Codes/ICD:**  
Medication type documentation

**5. Denial Conditions:**
- CRYSTALLOID_ONLY

**6. Detection Logic:**  
IF code = A0432 AND non_crystalloid_med_count < 3 AND als2_procedure = false THEN DENY

**7. Simulated Claims:**

| Claim | DOS | Code | Result |
|-------|-----|------|--------|
| CLM-013 | 2025-01-15 | A0432 | **DENIED: AMB-ALS2-CRYSTAL** |
| CLM-014 | 2025-01-15 | A0432 | **PAID** |

---

### RULE AMB-013: BLS Inappropriate Staffing
**Severity:** 🟡 MEDIUM

**1. Denial Code Description:**  
`AMB-BLS-STAFF` - BLS ambulance must be staffed by at least two people with at least one EMT-Basic certified by state/local authority.

**2. CPT/HCPCS Codes Required:**
| Codes | Source |
|-------|--------|
| A0429 | Inline (policy text) |

**3. Modifiers:**  
N/A

**4. Other Codes/ICD:**  
Staff certification documentation

**5. Denial Conditions:**
- INSUFFICIENT_STAFF
- NO_EMT_BASIC

**6. Detection Logic:**  
IF code = A0429 AND (staff_count < 2 OR emt_basic_certified = false) THEN DENY

**7. Simulated Claims:**

| Claim | DOS | Code | Result |
|-------|-----|------|--------|
| CLM-025 | 2025-01-15 | A0429 | **DENIED: AMB-BLS-STAFF** |
| CLM-026 | 2025-01-15 | A0429 | **PAID** |

---

### RULE AMB-014: ALS Inappropriate Staffing
**Severity:** 🟡 MEDIUM

**1. Denial Code Description:**  
`AMB-ALS-STAFF` - ALS ambulance must be staffed by at least two people with at least one EMT-Intermediate or EMT-Paramedic certified.

**2. CPT/HCPCS Codes Required:**
| Codes | Source |
|-------|--------|
| A0431, A0432 | Inline (policy text) |

**3. Modifiers:**  
N/A

**4. Other Codes/ICD:**  
Staff certification documentation

**5. Denial Conditions:**
- INSUFFICIENT_STAFF
- NO_EMT_INTERMEDIATE_PARAMEDIC

**6. Detection Logic:**  
IF code IN ['A0431','A0432'] AND (staff_count < 2 OR (emt_intermediate = false AND emt_paramedic = false)) THEN DENY

**7. Simulated Claims:**

| Claim | DOS | Code | Result |
|-------|-----|------|--------|
| CLM-027 | 2025-01-15 | A0431 | **DENIED: AMB-ALS-STAFF** |
| CLM-028 | 2025-01-15 | A0431 | **PAID** |

---

### LOW SEVERITY - Nice to Have
*These rules are inferred or provide additional validation.*

---

### RULE AMB-011: Same Day Multiple Transport Same Supplier
**Severity:** 🟢 LOW

**1. Denial Code Description:**  
`AMB-DUP-TRANSPORT` - Multiple ambulance transports by same supplier for same patient on same day may be denied unless medically necessary and properly documented.

**2. CPT/HCPCS Codes Required:**
| Codes | Source |
|-------|--------|
| A0021, A0225, A0380, A0390, A0420, A0425, A0426, A0427, A0428, A0429... | Inline (policy text) |

**3. Modifiers:**  
Different origin/destination combinations may be required

**4. Other Codes/ICD:**  
N/A

**5. Denial Conditions:**
- SAME_DAY
- SAME_PATIENT
- SAME_SUPPLIER
- DUPLICATE_TRANSPORT

**6. Detection Logic:**  
IF COUNT(ambulance_codes) > 1 AND same_date AND same_patient AND same_TIN THEN FLAG_FOR_REVIEW

**7. Simulated Claims:**

| Claim | DOS | Code | Result |
|-------|-----|------|--------|
| CLM-021 | 2025-01-15 | A0427 | **PAID** |
| CLM-022 | 2025-01-15 | A0427 | **DENIED: AMB-DUP-TRANSPORT** |


---

## FRAUD TACTICS / EXPLOITATION PATTERNS

### HIGH RISK - Priority Detection
*These tactics have significant financial impact and should be prioritized for detection.*

---

### TACTIC AMB-FT001: Provider Type Misrepresentation
**Risk Level:** 🔴 HIGH RISK

**1. Description:**  
Non-ambulance providers falsely register as ambulance suppliers or use ambulance supplier NPIs to bill ambulance codes.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|
| A0427, A0428, A0429, A0431, A0432 | Inline |

**3. Modifiers Misused:**  
RH, SH

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Emergency room physicians or other providers obtain ambulance supplier credentials or use borrowed NPIs to bill high-value ambulance transport codes.

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F1 | A0432 | ALS2 transport | Maximize revenue using ambulance rates |

---

### TACTIC AMB-FT004: Bundled Service Unbundling
**Risk Level:** 🔴 HIGH RISK

**1. Description:**  
Billing bundled services separately by using different dates, providers, or TINs to avoid same-day edits.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|
| A0427 | Inline |
| E0424, E0431, E0434 | [Ambulance Bundled Codes List](kg\attachments\2026R0123A\ambulance_bundled_codes_list.csv) |

**3. Modifiers Misused:**  
59, XE, XP, XS

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Split bundled services across multiple days or use different TINs within same organization to bill oxygen, supplies, and transport separately.

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F4A | A0427 | Transport | Bill transport |
| CLM-F4B | E0424 | Oxygen equipment | Unbundle oxygen from transport |

---

### TACTIC AMB-FT006: ALS2 Medication Fabrication
**Risk Level:** 🔴 HIGH RISK

**1. Description:**  
Falsely documenting three or more medication administrations to justify ALS2 billing when only basic transport was provided.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|
| A0432 | Inline |

**3. Modifiers Misused:**  
RH, SH

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Create false documentation showing multiple IV push medications or continuous infusions that were never administered.

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F6 | A0432 | Multiple medication administrations | Upcode from BLS to ALS2 |

---

### TACTIC AMB-FT007: ALS2 Procedure Falsification
**Risk Level:** 🔴 HIGH RISK

**1. Description:**  
Documenting non-existent ALS2 procedures (intubation, defibrillation, etc.) to justify higher level billing.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|
| A0432 | Inline |

**3. Modifiers Misused:**  
SH, RH

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Falsely document performing endotracheal intubation, manual defibrillation, or other ALS2 procedures that never occurred.

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F7 | A0432 | Emergency intubation performed | Justify ALS2 without meeting criteria |

---

### TACTIC AMB-FT009: Multiple Transport Billing Scheme
**Risk Level:** 🔴 HIGH RISK

**1. Description:**  
Billing multiple transports for same patient on same day using different modifiers or slight time variations.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|
| A0427, A0428, A0431 | Inline |

**3. Modifiers Misused:**  
RH, HR, SH, HS

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Bill round-trip as separate transports or create phantom intermediate stops to justify multiple transport codes.

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F9A | A0427 | Transport to hospital | Bill outbound trip |
| CLM-F9B | A0427 | Return transport | Bill return as separate transport |

---

### TACTIC AMB-FT012: TIN Manipulation for Bundling Avoidance
**Risk Level:** 🔴 HIGH RISK

**1. Description:**  
Using multiple TINs within same organization to bill bundled services separately and avoid same-supplier edits.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|
| A0427 | Inline |
| E0424, E0431, E0434 | [Ambulance Bundled Codes List](kg\attachments\2026R0123A\ambulance_bundled_codes_list.csv) |

**3. Modifiers Misused:**  
RH

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Register multiple TINs for same ambulance company and alternate between them to bill transport and bundled services separately.

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F12A | A0427 | Transport service | Bill transport under TIN 1 |
| CLM-F12B | E0424 | Oxygen equipment | Bill bundled service under different TIN |

---

### TACTIC AMB-FT013: ALS1 Criteria Fabrication
**Risk Level:** 🔴 HIGH RISK

**1. Description:**  
Falsely documenting ALS assessments or interventions to justify ALS1 billing when only BLS transport was provided.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|
| A0431 | Inline |

**3. Modifiers Misused:**  
RH, SH

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Create false documentation of ALS assessments or interventions that never occurred to upcode from BLS to ALS1.

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F13 | A0431 | ALS assessment performed | Upcode from BLS to ALS1 |

---

### TACTIC AMB-FT018: Cross-Date Bundled Service Billing
**Risk Level:** 🔴 HIGH RISK

**1. Description:**  
Billing bundled services on different dates from transport to avoid same-day edits while claiming they were part of same episode.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|
| A0427 | Inline |
| E0424, E0431, E0434 | [Ambulance Bundled Codes List](kg\attachments\2026R0123A\ambulance_bundled_codes_list.csv) |

**3. Modifiers Misused:**  
RH

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Bill oxygen, supplies, or other bundled services on day before or after transport, claiming they were 'preparation' or 'follow-up' services.

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F18A | A0427 | Ambulance transport | Bill transport |
| CLM-F18B | E0424 | Pre-transport oxygen setup | Bill bundled service separately |

---

### TACTIC AMB-FT019: Level of Service Upcoding
**Risk Level:** 🔴 HIGH RISK

**1. Description:**  
Systematically billing higher levels of ambulance service (ALS2 instead of ALS1, ALS1 instead of BLS) without meeting criteria.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|
| A0429, A0431, A0432 | Inline |

**3. Modifiers Misused:**  
RH, SH

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Always bill the highest level code regardless of actual service provided, creating minimal documentation to support the higher level.

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F19 | XXXXX | ALS2 with medications | Maximize reimbursement through upcoding |

---

### TACTIC AMB-FT020: Modifier Reversal Scheme
**Risk Level:** 🔴 HIGH RISK

**1. Description:**  
Billing round-trip transports by reversing origin/destination modifiers to make them appear as separate, unrelated transports.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|
| A0427, A0428, A0431 | Inline |

**3. Modifiers Misused:**  
RH, HR, SH, HS

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Bill outbound trip as RH (residence to hospital) and return trip as HR (hospital to residence) on same day, claiming they are separate medical necessities.

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F20A | A0427 | Emergency transport to hospital | Bill outbound leg |
| CLM-F20B | A0427 | Medical transport home | Bill return leg as separate service |

---

### TACTIC AMB-FT022: Specialty Code Manipulation
**Risk Level:** 🔴 HIGH RISK

**1. Description:**  
Changing provider specialty codes in billing systems to appear as ambulance suppliers when actually operating as other provider types.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|
| A0427, A0431, A0432 | Inline |

**3. Modifiers Misused:**  
RH, SH

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Medical transport companies or other providers temporarily change their specialty designation to 'Ambulance Supplier' for billing purposes.

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F22 | A0432 | ALS2 ambulance service | Access ambulance reimbursement rates |

---

### MEDIUM RISK - Standard Detection
*These tactics should be monitored as part of routine fraud detection.*

---

### TACTIC AMB-FT002: Modifier Manipulation
**Risk Level:** 🟡 MEDIUM RISK

**1. Description:**  
Using invalid or inappropriate origin/destination modifiers to bypass edits or inflate reimbursement.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|
| A0427, A0428, A0431, A0432 | Inline |

**3. Modifiers Misused:**  
Invalid combinations, XX, ZZ

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Providers use non-existent modifier combinations or manipulate origin/destination codes to confuse claim processing systems.

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F2 | A0432 | Special transport | Bypass modifier validation |

---

### TACTIC AMB-FT005: Inpatient Date Manipulation
**Risk Level:** 🟡 MEDIUM RISK

**1. Description:**  
Manipulating service dates or admission/discharge dates to avoid inpatient overlap edits for facility-to-facility transports.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|
| A0427, A0428 | Inline |

**3. Modifiers Misused:**  
HH, DH, HD

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Backdate ambulance services to admission date or forward-date to discharge date to avoid the overlap restriction.

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F5 | A0427 | Admission date transport | Avoid inpatient overlap by using admit date |

---

### TACTIC AMB-FT008: Crystalloid Fluid Misrepresentation
**Risk Level:** 🟡 MEDIUM RISK

**1. Description:**  
Counting crystalloid fluids toward the three medication requirement or misrepresenting crystalloids as non-crystalloid medications.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|
| A0432 | Inline |

**3. Modifiers Misused:**  
RH

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Document saline or lactated ringers as 'medications' or mislabel them as non-crystalloid drugs to meet ALS2 criteria.

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F8 | A0432 | Three medication administrations | Use crystalloids to meet medication count |

---

### TACTIC AMB-FT010: Physician Service Code Switching
**Risk Level:** 🟡 MEDIUM RISK

**1. Description:**  
Physicians billing ambulance codes instead of appropriate physician service codes, or vice versa to maximize reimbursement.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|
| A0427, A0431, A0432 | Inline |

**3. Modifiers Misused:**  
RH, SH

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Emergency physicians bill ambulance transport codes when they should bill CPR or other physician services, choosing whichever pays more.

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F10 | A0432 | Provided ALS2 care in ambulance | Bill higher-paying ambulance code instead of physician service |

---

### TACTIC AMB-FT011: Modifier Shopping
**Risk Level:** 🟡 MEDIUM RISK

**1. Description:**  
Testing different modifier combinations to find ones that bypass edits or result in higher reimbursement.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|
| A0427, A0428, A0431, A0432 | Inline |

**3. Modifiers Misused:**  
Various combinations

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Systematically try different origin/destination combinations to find the highest-paying modifier or one that avoids denials.

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F11 | A0432 | Scene to hospital | Use highest-paying modifier regardless of actual origin/destination |

---

### TACTIC AMB-FT014: Staffing Requirement Falsification
**Risk Level:** 🟡 MEDIUM RISK

**1. Description:**  
Falsifying staff certifications or counts to meet BLS/ALS staffing requirements while billing appropriate codes.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|
| A0429, A0431, A0432 | Inline |

**3. Modifiers Misused:**  
RH

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Document EMT-Basic, EMT-Intermediate, or EMT-Paramedic certifications that don't exist or claim adequate staffing when understaffed.

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F14 | A0431 | Properly staffed ALS transport | Bill ALS without proper certification |

---

### TACTIC AMB-FT016: Date Shifting for Overlap Avoidance
**Risk Level:** 🟡 MEDIUM RISK

**1. Description:**  
Manipulating ambulance service dates to just before admission or just after discharge to avoid inpatient overlap denials.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|
| A0427, A0428 | Inline |

**3. Modifiers Misused:**  
HH, DH, HD

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Schedule or document ambulance services on admission or discharge dates specifically to avoid the overlap edit while still billing facility-to-facility transports.

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F16 | A0427 | Discharge date transport | Avoid overlap by using discharge date |

---

### TACTIC AMB-FT017: Phantom Intermediate Stops
**Risk Level:** 🟡 MEDIUM RISK

**1. Description:**  
Creating false documentation of intermediate stops at physician offices to justify X modifier usage and additional billing.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|
| A0427, A0428 | Inline |

**3. Modifiers Misused:**  
RX, SX, HX

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Document non-existent stops at physician offices during transport to justify using X destination modifier and potentially bill additional services.

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F17 | A0427 | Stop at physician office en route | Create phantom stop to justify modifier |

---

### TACTIC AMB-FT021: Equipment Unbundling with Time Gaps
**Risk Level:** 🟡 MEDIUM RISK

**1. Description:**  
Billing bundled equipment and supplies with small time gaps or on adjacent dates to avoid same-day edits.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|
| A0427 | Inline |
| E0424, E0431, E0434 | [Ambulance Bundled Codes List](kg\attachments\2026R0123A\ambulance_bundled_codes_list.csv) |

**3. Modifiers Misused:**  
RH

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Bill transport at 11:59 PM and bundled services at 12:01 AM next day, or use similar time manipulation to create separate dates.

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F21A | A0427 | Late night transport | Bill transport just before midnight |
| CLM-F21B | E0424 | Early morning oxygen | Bill bundled service after midnight |

---

### TACTIC AMB-FT023: Documentation Timing Fraud
**Risk Level:** 🟡 MEDIUM RISK

**1. Description:**  
Backdating or forward-dating documentation to support billing decisions and avoid various edits and restrictions.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|
| A0431, A0432 | Inline |

**3. Modifiers Misused:**  
RH, HH

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Alter documentation dates to support higher level billing, avoid inpatient overlaps, or meet other policy requirements after the fact.

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F23 | A0432 | ALS2 with procedures | Backdate documentation to support billing |

---

### LOW RISK - Monitoring
*These tactics are less common but should still be monitored.*

---

### TACTIC AMB-FT003: X Modifier Position Exploitation
**Risk Level:** 🟢 LOW RISK

**1. Description:**  
Deliberately placing X in wrong position or using multiple X modifiers to create billing confusion.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|
| A0427, A0428 | Inline |

**3. Modifiers Misused:**  
XH, XR, XX

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Providers exploit system weaknesses by using invalid X positions hoping automated systems won't catch the error.

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F3 | A0427 | Intermediate stop transport | Bill for non-existent intermediate stop |

---

### TACTIC AMB-FT015: Code Range Exploitation
**Risk Level:** 🟢 LOW RISK

**1. Description:**  
Using invalid A-codes or manipulating code numbers to bypass system edits while appearing to use valid codes.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|
| A0100, A0200, A1000 | Inline |

**3. Modifiers Misused:**  
RH

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Use codes outside the valid A0021, A0225-A0999 range hoping systems won't catch invalid codes or will default to paying.

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F15 | A0100 | Ambulance transport | Use invalid code to bypass edits |


---

## Summary Tables

### Denial Rules Summary (Sorted by Severity)
| Severity | Rule ID | Denial Code | Description | Key Condition |
|----------|---------|-------------|-------------|---------------|
| 🔴 CRITICAL | AMB-001 | AMB-PROV-INELIG | Non-Ambulance Supplier Restriction | NON_AMBULANCE_PROVIDER |
| 🔴 CRITICAL | AMB-002 | AMB-MOD-MISSING | Missing Origin/Destination Modifier | MISSING_MODIFIER |
| 🔴 CRITICAL | AMB-003 | AMB-MOD-X-POS | Invalid X Modifier Position | X_FIRST_POSITION |
| 🔴 CRITICAL | AMB-004 | AMB-BUNDLE-SAME | Bundled Services Same Day Same Prov... | SAME_DAY |
| 🔴 CRITICAL | AMB-005 | AMB-INPT-OVERLAP | Inpatient Overlap HH/DH/HD Modifier... | INPATIENT_OVERLAP |
| 🔴 CRITICAL | AMB-006 | AMB-ALS2-MED-COUNT | ALS2 Insufficient Medication Admini... | INSUFFICIENT_MEDICATIONS |
| 🔴 CRITICAL | AMB-008 | AMB-ALS2-NO-PROC | ALS2 Missing Required Procedure | NO_QUALIFYING_PROCEDURE |
| 🔴 CRITICAL | AMB-009 | AMB-MOD-INVALID | Invalid Modifier Combination | INVALID_COMBINATION |
| 🔴 CRITICAL | AMB-010 | AMB-PHYS-RESTRICT | Physician Ambulance Code Restrictio... | PHYSICIAN_PROVIDER |
| 🔴 CRITICAL | AMB-012 | AMB-ALS1-CRITERIA | ALS1 Missing Assessment or Interven... | NO_ALS_ASSESSMENT |
| 🔴 CRITICAL | AMB-015 | AMB-CODE-RANGE | Invalid Code Range | INVALID_CODE_RANGE |
| 🟡 MEDIUM | AMB-007 | AMB-ALS2-CRYSTAL | ALS2 Invalid Crystalloid Fluid Coun... | CRYSTALLOID_ONLY |
| 🟡 MEDIUM | AMB-013 | AMB-BLS-STAFF | BLS Inappropriate Staffing | INSUFFICIENT_STAFF |
| 🟡 MEDIUM | AMB-014 | AMB-ALS-STAFF | ALS Inappropriate Staffing | INSUFFICIENT_STAFF |
| 🟢 LOW | AMB-011 | AMB-DUP-TRANSPORT | Same Day Multiple Transport Same Su... | SAME_DAY |

### Fraud Tactics Summary (Sorted by Risk)
| Risk | Tactic ID | Tactic Name |
|------|-----------|-------------|
| 🔴 HIGH | AMB-FT001 | Provider Type Misrepresentation |
| 🔴 HIGH | AMB-FT004 | Bundled Service Unbundling |
| 🔴 HIGH | AMB-FT006 | ALS2 Medication Fabrication |
| 🔴 HIGH | AMB-FT007 | ALS2 Procedure Falsification |
| 🔴 HIGH | AMB-FT009 | Multiple Transport Billing Scheme |
| 🔴 HIGH | AMB-FT012 | TIN Manipulation for Bundling Avoidance |
| 🔴 HIGH | AMB-FT013 | ALS1 Criteria Fabrication |
| 🔴 HIGH | AMB-FT018 | Cross-Date Bundled Service Billing |
| 🔴 HIGH | AMB-FT019 | Level of Service Upcoding |
| 🔴 HIGH | AMB-FT020 | Modifier Reversal Scheme |
| 🔴 HIGH | AMB-FT022 | Specialty Code Manipulation |
| 🟡 MEDIUM | AMB-FT002 | Modifier Manipulation |
| 🟡 MEDIUM | AMB-FT005 | Inpatient Date Manipulation |
| 🟡 MEDIUM | AMB-FT008 | Crystalloid Fluid Misrepresentation |
| 🟡 MEDIUM | AMB-FT010 | Physician Service Code Switching |
| 🟡 MEDIUM | AMB-FT011 | Modifier Shopping |
| 🟡 MEDIUM | AMB-FT014 | Staffing Requirement Falsification |
| 🟡 MEDIUM | AMB-FT016 | Date Shifting for Overlap Avoidance |
| 🟡 MEDIUM | AMB-FT017 | Phantom Intermediate Stops |
| 🟡 MEDIUM | AMB-FT021 | Equipment Unbundling with Time Gaps |
| 🟡 MEDIUM | AMB-FT023 | Documentation Timing Fraud |
| 🟢 LOW | AMB-FT003 | X Modifier Position Exploitation |
| 🟢 LOW | AMB-FT015 | Code Range Exploitation |

---

## Attachments

- [Ambulance Bundled Codes List](kg\attachments\2026R0123A\ambulance_bundled_codes_list.csv) - A comprehensive list of medical equipment and supply codes that are bundled with ambulance transport services and cannot be billed separately. This attachment identifies HCPCS codes for oxygen equipment and other medical supplies that are considered included in ambulance transport reimbursement.

---

*Generated by Pattern Discovery Agent on 2026-01-30 11:55:34*