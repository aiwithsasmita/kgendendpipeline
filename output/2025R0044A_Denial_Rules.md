# After Hours and Weekend Care Policy - Denial Rules & Fraud Tactics

**Policy Number:** 2025R0044A  
**Generated:** 2026-01-30 13:36  

---

## Policy Summary

UnitedHealthcare policy for after hours and weekend care codes (99050-99060). Only codes 99050 and 99051 are reimbursed for participating primary care providers in specific places of service. Codes 99053, 99056, 99058, and 99060 are never reimbursed as they are bundled into other services.

---

## Code Reference Tables

### Inline Codes (from policy text)
| Code | Type |
|------|------|
| 99050 | CPT |
| 99051 | CPT |
| 99053 | CPT |
| 99056 | CPT |
| 99058 | CPT |
| 99060 | CPT |


---

## DENIAL RULES

### CRITICAL SEVERITY - Must Implement
*These rules are explicitly stated as denial triggers in the policy text.*

---

### RULE AHW-001: Non-Reimbursable After Hours Codes
**Severity:** 🔴 CRITICAL

**1. Denial Code Description:**  
`AHW-BUNDLE` - CPT codes 99053, 99056, 99058, and 99060 are never separately reimbursed as they are bundled into payment for other services provided on the same day

**2. CPT/HCPCS Codes Required:**
| Codes | Source |
|-------|--------|
| 99053, 99056, 99058, 99060 | Inline (policy text) |

**3. Modifiers:**  
No modifiers will override this bundling edit

**4. Other Codes/ICD:**  
N/A

**5. Denial Conditions:**
- ALWAYS_DENIED

**6. Detection Logic:**  
IF code IN (99053, 99056, 99058, 99060) THEN DENY

**7. Simulated Claims:**

| Claim | DOS | Code | Result |
|-------|-----|------|--------|
| CLM-001 | 2025-01-15 | 99053 | **DENIED: AHW-BUNDLE** |
| CLM-002 | 2025-01-15 | 99056 | **DENIED: AHW-BUNDLE** |
| CLM-003 | 2025-01-15 | 99058 | **DENIED: AHW-BUNDLE** |

---

### RULE AHW-002: Non-Primary Care Provider Restriction
**Severity:** 🔴 CRITICAL

**1. Denial Code Description:**  
`AHW-PROV-TYPE` - CPT codes 99050 and 99051 are only reimbursed to participating primary care providers with specific specialties

**2. CPT/HCPCS Codes Required:**
| Codes | Source |
|-------|--------|
| 99050, 99051 | Inline (policy text) |

**3. Modifiers:**  
N/A

**4. Other Codes/ICD:**  
Provider specialty codes must match approved list

**5. Denial Conditions:**
- NON_PRIMARY_CARE_PROVIDER

**6. Detection Logic:**  
IF code IN (99050, 99051) AND provider_specialty NOT IN (Adolescent Medicine, Pediatric-Adolescent, Pediatrics, Family Nurse Practitioner, Nurse Practitioner, Pediatric Nurse Practitioner, Advanced Registered Nurse Practitioner, Family Practice, General Practice, Geriatric Medicine, Gynecology, Obstetrics & Gynecology, Obstetrics, Internal Medicine, Certified Nurse Midwife, Physician Assistant) THEN DENY

**7. Simulated Claims:**

| Claim | DOS | Code | Result |
|-------|-----|------|--------|
| CLM-004 | 2025-01-15 | 99050 | **DENIED: AHW-PROV-TYPE** |
| CLM-005 | 2025-01-15 | 99050 | **PAID** |

---

### RULE AHW-003: Non-Participating Provider Restriction
**Severity:** 🔴 CRITICAL

**1. Denial Code Description:**  
`AHW-NON-PAR` - CPT codes 99050 and 99051 are only reimbursed to participating (in-network) primary care providers

**2. CPT/HCPCS Codes Required:**
| Codes | Source |
|-------|--------|
| 99050, 99051 | Inline (policy text) |

**3. Modifiers:**  
N/A

**4. Other Codes/ICD:**  
N/A

**5. Denial Conditions:**
- NON_PARTICIPATING_PROVIDER

**6. Detection Logic:**  
IF code IN (99050, 99051) AND provider_status != 'PARTICIPATING' THEN DENY

**7. Simulated Claims:**

| Claim | DOS | Code | Result |
|-------|-----|------|--------|
| CLM-006 | 2025-01-15 | 99050 | **DENIED: AHW-NON-PAR** |
| CLM-007 | 2025-01-15 | 99050 | **PAID** |

---

### RULE AHW-004: Invalid Place of Service Restriction
**Severity:** 🔴 CRITICAL

**1. Denial Code Description:**  
`AHW-POS-INVALID` - CPT codes 99050 and 99051 are only reimbursed when reported with approved CMS non-facility place of service designations

**2. CPT/HCPCS Codes Required:**
| Codes | Source |
|-------|--------|
| 99050, 99051 | Inline (policy text) |

**3. Modifiers:**  
N/A

**4. Other Codes/ICD:**  
Valid POS codes: 03, 05, 07, 11, 49, 50, 71, 72

**5. Denial Conditions:**
- INVALID_PLACE_OF_SERVICE

**6. Detection Logic:**  
IF code IN (99050, 99051) AND place_of_service NOT IN (03, 05, 07, 11, 49, 50, 71, 72) THEN DENY

**7. Simulated Claims:**

| Claim | DOS | Code | Result |
|-------|-----|------|--------|
| CLM-008 | 2025-01-15 | 99050 | **DENIED: AHW-POS-INVALID** |
| CLM-009 | 2025-01-15 | 99050 | **PAID** |

---

### RULE AHW-005: 99050 Without Basic Service
**Severity:** 🔴 CRITICAL

**1. Denial Code Description:**  
`AHW-NO-BASIC` - CPT code 99050 must be billed in addition to basic services on the same date of service

**2. CPT/HCPCS Codes Required:**
| Codes | Source |
|-------|--------|
| 99050 | Inline (policy text) |

**3. Modifiers:**  
N/A

**4. Other Codes/ICD:**  
Must have accompanying basic service code

**5. Denial Conditions:**
- SAME_DAY
- SAME_PATIENT
- NO_BASIC_SERVICE

**6. Detection Logic:**  
IF code = 99050 AND NOT EXISTS (basic_service_code on same DOS for same patient) THEN DENY

**7. Simulated Claims:**

| Claim | DOS | Code | Result |
|-------|-----|------|--------|
| CLM-010 | 2025-01-15 | 99050 | **DENIED: AHW-NO-BASIC** |
| CLM-011 | 2025-01-15 | 99050 | **PAID** |

---

### RULE AHW-006: 99051 Without Acute Care Service
**Severity:** 🔴 CRITICAL

**1. Denial Code Description:**  
`AHW-NO-ACUTE` - CPT code 99051 must be billed in addition to acute care services (not preventive medicine codes) on the same date of service

**2. CPT/HCPCS Codes Required:**
| Codes | Source |
|-------|--------|
| 99051 | Inline (policy text) |

**3. Modifiers:**  
N/A

**4. Other Codes/ICD:**  
Must have accompanying acute care service code, NOT preventive medicine codes

**5. Denial Conditions:**
- SAME_DAY
- SAME_PATIENT
- NO_ACUTE_SERVICE

**6. Detection Logic:**  
IF code = 99051 AND NOT EXISTS (acute_care_code on same DOS for same patient) THEN DENY

**7. Simulated Claims:**

| Claim | DOS | Code | Result |
|-------|-----|------|--------|
| CLM-012 | 2025-01-15 | 99051 | **DENIED: AHW-NO-ACUTE** |
| CLM-013 | 2025-01-15 | 99051 | **PAID** |

---

### RULE AHW-008: Facility Place of Service Restriction
**Severity:** 🔴 CRITICAL

**1. Denial Code Description:**  
`AHW-FACILITY-POS` - CPT codes 99050 and 99051 are only reimbursed in CMS non-facility place of service designations, not facility settings

**2. CPT/HCPCS Codes Required:**
| Codes | Source |
|-------|--------|
| 99050, 99051 | Inline (policy text) |

**3. Modifiers:**  
N/A

**4. Other Codes/ICD:**  
Facility POS codes like 21, 22, 23 are excluded

**5. Denial Conditions:**
- FACILITY_PLACE_OF_SERVICE

**6. Detection Logic:**  
IF code IN (99050, 99051) AND place_of_service IN (facility_pos_codes) THEN DENY

**7. Simulated Claims:**

| Claim | DOS | Code | Result |
|-------|-----|------|--------|
| CLM-016 | 2025-01-15 | 99050 | **DENIED: AHW-FACILITY-POS** |
| CLM-017 | 2025-01-15 | 99051 | **DENIED: AHW-FACILITY-POS** |

---

### RULE AHW-009: Multiple After Hours Codes Same Day
**Severity:** 🔴 CRITICAL

**1. Denial Code Description:**  
`AHW-MULT-SAME-DAY` - Only one after hours code (99050 or 99051) should be billed per patient per day

**2. CPT/HCPCS Codes Required:**
| Codes | Source |
|-------|--------|
| 99050, 99051 | Inline (policy text) |

**3. Modifiers:**  
N/A

**4. Other Codes/ICD:**  
N/A

**5. Denial Conditions:**
- SAME_DAY
- SAME_PATIENT
- MULTIPLE_AH_CODES

**6. Detection Logic:**  
IF COUNT(codes IN (99050, 99051) for same patient same DOS) > 1 THEN DENY subsequent

**7. Simulated Claims:**

| Claim | DOS | Code | Result |
|-------|-----|------|--------|
| CLM-018 | 2025-01-15 | 99050 | **PAID** |
| CLM-019 | 2025-01-15 | 99051 | **DENIED: AHW-MULT-SAME-DAY** |

---

### RULE AHW-010: Non-CMS Compliant POS Code
**Severity:** 🔴 CRITICAL

**1. Denial Code Description:**  
`AHW-NON-CMS-POS` - After hours codes must use valid CMS place of service codes, not proprietary or invalid POS codes

**2. CPT/HCPCS Codes Required:**
| Codes | Source |
|-------|--------|
| 99050, 99051 | Inline (policy text) |

**3. Modifiers:**  
N/A

**4. Other Codes/ICD:**  
Must use standard CMS POS codes

**5. Denial Conditions:**
- INVALID_POS_FORMAT

**6. Detection Logic:**  
IF code IN (99050, 99051) AND place_of_service NOT IN (valid_cms_pos_codes) THEN DENY

**7. Simulated Claims:**

| Claim | DOS | Code | Result |
|-------|-----|------|--------|
| CLM-020 | 2025-01-15 | 99050 | **DENIED: AHW-NON-CMS-POS** |
| CLM-021 | 2025-01-15 | 99050 | **PAID** |

---

### LOW SEVERITY - Nice to Have
*These rules are inferred or provide additional validation.*

---

### RULE AHW-007: 99051 With Preventive Medicine Code
**Severity:** 🟢 LOW

**1. Denial Code Description:**  
`AHW-PREV-MED` - CPT code 99051 cannot be billed with preventive medicine codes as it requires acute care services

**2. CPT/HCPCS Codes Required:**
| Codes | Source |
|-------|--------|
| 99051 | Inline (policy text) |

**3. Modifiers:**  
N/A

**4. Other Codes/ICD:**  
Preventive medicine codes (99381-99429 range typically)

**5. Denial Conditions:**
- SAME_DAY
- SAME_PATIENT
- WITH_PREVENTIVE_CODE

**6. Detection Logic:**  
IF code = 99051 AND EXISTS (preventive_medicine_code on same DOS for same patient) THEN DENY

**7. Simulated Claims:**

| Claim | DOS | Code | Result |
|-------|-----|------|--------|
| CLM-014 | 2025-01-15 | 99051 | **DENIED: AHW-PREV-MED** |
| CLM-015 | 2025-01-15 | 99051 | **PAID** |


---

## FRAUD TACTICS / EXPLOITATION PATTERNS

### HIGH RISK - Priority Detection
*These tactics have significant financial impact and should be prioritized for detection.*

---

### TACTIC AHW-FT001: Specialty Code Manipulation
**Risk Level:** 🔴 HIGH RISK

**1. Description:**  
Non-primary care providers falsely register or bill under primary care specialty codes to qualify for 99050/99051 reimbursement

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|
| 99050, 99051 | Inline |

**3. Modifiers Misused:**  
N/A

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Specialists change their registered specialty or use different NPIs with primary care specialties to bypass provider type restrictions

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F1 | 99050 | After hours primary care | Bypass specialty restriction |

---

### TACTIC AHW-FT002: Place of Service Code Swapping
**Risk Level:** 🔴 HIGH RISK

**1. Description:**  
Providers bill with approved POS codes when services were actually performed in non-qualifying locations

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|
| 99050, 99051 | Inline |

**3. Modifiers Misused:**  
N/A

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Provider performs service in hospital (POS 21) but bills with office POS (11) to qualify for after hours payment

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F2 | 99050 | Office after hours | Bypass POS restriction |

---

### TACTIC AHW-FT004: Acute Care Service Fabrication
**Risk Level:** 🔴 HIGH RISK

**1. Description:**  
Provider bills 99051 with fabricated acute care services or inappropriately converts preventive visits to acute care

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|
| 99051 | Inline |

**3. Modifiers Misused:**  
N/A

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Provider documents false acute symptoms or converts routine preventive visits to acute care visits to justify 99051

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F4 | 99051 | Weekend acute care | Convert preventive to acute for after hours pay |

---

### TACTIC AHW-FT005: Non-Participating Provider Shell Game
**Risk Level:** 🔴 HIGH RISK

**1. Description:**  
Non-participating providers use participating provider NPIs or create shell participating entities to bill after hours codes

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|
| 99050, 99051 | Inline |

**3. Modifiers Misused:**  
N/A

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Non-par providers obtain participating NPIs through shell companies or use other providers' NPIs to bypass participation requirement

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F5 | 99050 | Participating provider after hours | Bypass participation requirement |

---

### TACTIC AHW-FT008: Regular Hours Misrepresentation
**Risk Level:** 🔴 HIGH RISK

**1. Description:**  
Provider bills after hours codes for services provided during regular business hours by falsifying time documentation

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|
| 99050, 99051 | Inline |

**3. Modifiers Misused:**  
N/A

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Provider documents services as occurring outside regular hours when they actually occurred during normal business hours

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F8 | 99050 | After regular hours | False after hours claim |

---

### TACTIC AHW-FT011: Credential Misrepresentation
**Risk Level:** 🔴 HIGH RISK

**1. Description:**  
Non-qualified providers bill under qualified provider credentials to meet specialty requirements

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|
| 99050, 99051 | Inline |

**3. Modifiers Misused:**  
N/A

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Medical assistants, residents, or other non-qualified staff bill under attending physician or qualified provider NPIs

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F11 | 99050 | Physician after hours care | Bill under qualified provider |

---

### TACTIC AHW-FT013: Holiday/Weekend Fabrication
**Risk Level:** 🔴 HIGH RISK

**1. Description:**  
Provider falsely documents services as occurring on holidays or weekends to justify after hours billing

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|
| 99050, 99051 | Inline |

**3. Modifiers Misused:**  
N/A

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Provider changes date of service to weekend or holiday dates when service actually occurred on regular weekday

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F13 | 99051 | Weekend acute care | False weekend claim |

---

### TACTIC AHW-FT014: Urgent Care Center Misrepresentation
**Risk Level:** 🔴 HIGH RISK

**1. Description:**  
Urgent care centers bill with office POS codes and primary care specialties to qualify for after hours reimbursement

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|
| 99050, 99051 | Inline |

**3. Modifiers Misused:**  
N/A

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Urgent care facilities register as family practice offices and use office POS codes to bypass facility restrictions

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F14 | 99050 | Office after hours | Misrepresent facility type |

---

### TACTIC AHW-FT016: Cross-State Licensing Fraud
**Risk Level:** 🔴 HIGH RISK

**1. Description:**  
Providers use out-of-state licenses or NPIs to bill in states where they're not properly credentialed as participating providers

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|
| 99050, 99051 | Inline |

**3. Modifiers Misused:**  
N/A

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Provider uses NPI from different state where they have participating status to bill in non-participating state

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F16 | 99050 | Participating provider after hours | Use out-of-state participating status |

---

### TACTIC AHW-FT018: Emergency Department Billing Fraud
**Risk Level:** 🔴 HIGH RISK

**1. Description:**  
Emergency department physicians bill after hours codes claiming they're primary care providers in office settings

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|
| 99050, 99051 | Inline |

**3. Modifiers Misused:**  
N/A

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
ED physicians register secondary specialties as family practice and bill ED visits with office POS codes plus after hours codes

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F18 | 99050 | Primary care after hours | ED physician billing as primary care |

---

### TACTIC AHW-FT019: Retroactive After Hours Documentation
**Risk Level:** 🔴 HIGH RISK

**1. Description:**  
Provider retroactively changes documentation to show services were provided after hours when they were not

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|
| 99050, 99051 | Inline |

**3. Modifiers Misused:**  
N/A

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Provider goes back and modifies medical records to show different times or dates to justify after hours billing

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F19 | 99050 | After hours service | Retroactive documentation fraud |

---

### MEDIUM RISK - Standard Detection
*These tactics should be monitored as part of routine fraud detection.*

---

### TACTIC AHW-FT003: Phantom Basic Service Billing
**Risk Level:** 🟡 MEDIUM RISK

**1. Description:**  
Provider bills 99050 with fabricated or minimal basic service codes to meet the 'in addition to' requirement

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|
| 99050 | Inline |

**3. Modifiers Misused:**  
N/A

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Provider adds minimal E&M codes or fabricates basic services to justify billing 99050

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F3 | 99050 | After hours with basic service | Bill after hours without legitimate service |

---

### TACTIC AHW-FT006: Bundled Code Unbundling with Modifiers
**Risk Level:** 🟡 MEDIUM RISK

**1. Description:**  
Providers attempt to bill denied codes 99053, 99056, 99058, 99060 with unbundling modifiers claiming separate services

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|
| 99053, 99056, 99058, 99060 | Inline |

**3. Modifiers Misused:**  
59, XE, XP, XS, XU

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Provider adds modifier 59 or X-modifiers to bundled codes claiming they represent distinct services

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F6 | 99053 | Distinct after hours service | Unbundle denied code for payment |

---

### TACTIC AHW-FT007: Date Splitting for Multiple After Hours
**Risk Level:** 🟡 MEDIUM RISK

**1. Description:**  
Provider splits single encounter across multiple dates to bill multiple after hours codes

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|
| 99050, 99051 | Inline |

**3. Modifiers Misused:**  
N/A

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Provider documents single after hours encounter as occurring on consecutive days to bill both 99050 and 99051

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F7 | 99050 | After hours basic | Split single encounter |
| CLM-F7B | 99051 | Weekend acute follow-up | Same encounter different date |

---

### TACTIC AHW-FT009: Multiple Provider Same Encounter
**Risk Level:** 🟡 MEDIUM RISK

**1. Description:**  
Multiple providers from same practice bill after hours codes for same patient encounter

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|
| 99050, 99051 | Inline |

**3. Modifiers Misused:**  
N/A

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Different NPIs within same TIN bill after hours codes for same patient visit claiming different aspects of care

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F9A | 99050 | After hours evaluation | Duplicate billing |
| CLM-F9B | 99051 | After hours treatment | Same encounter different NPI |

---

### TACTIC AHW-FT010: Telemedicine POS Manipulation
**Risk Level:** 🟡 MEDIUM RISK

**1. Description:**  
Provider bills telemedicine services with office POS codes to qualify for after hours reimbursement

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|
| 99050, 99051 | Inline |

**3. Modifiers Misused:**  
95, GT

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Provider performs telemedicine but bills with office POS 11 instead of appropriate telemedicine POS to qualify for after hours codes

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F10 | 99050 | Office after hours | Misrepresent telemedicine as office visit |

---

### TACTIC AHW-FT012: Service Level Upcoding
**Risk Level:** 🟡 MEDIUM RISK

**1. Description:**  
Provider bills higher level E&M codes with after hours codes to maximize reimbursement without meeting documentation requirements

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|
| 99050, 99051 | Inline |

**3. Modifiers Misused:**  
N/A

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Provider bills 99215 + 99050 for simple visits that should be 99212 + 99050 to maximize payment

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F12 | 99050 | Complex after hours visit | Upcode E&M with after hours |

---

### TACTIC AHW-FT015: Preventive to Acute Conversion
**Risk Level:** 🟡 MEDIUM RISK

**1. Description:**  
Provider converts scheduled preventive visits to acute care visits during after hours to bill 99051

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|
| 99051 | Inline |

**3. Modifiers Misused:**  
N/A

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Provider schedules routine physical but documents acute symptoms during after hours visit to justify 99051 billing

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F15 | 99051 | Weekend acute care | Convert preventive to acute |

---

### TACTIC AHW-FT020: Satellite Office POS Manipulation
**Risk Level:** 🟡 MEDIUM RISK

**1. Description:**  
Providers create phantom satellite offices or use closed office locations to justify office POS codes for after hours billing

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|
| 99050, 99051 | Inline |

**3. Modifiers Misused:**  
N/A

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Provider registers multiple office locations or uses closed offices to bill with office POS when services performed elsewhere

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F20 | 99050 | Office after hours | Phantom office location |

---

### LOW RISK - Monitoring
*These tactics are less common but should still be monitored.*

---

### TACTIC AHW-FT017: Modifier Stacking for Bundled Codes
**Risk Level:** 🟢 LOW RISK

**1. Description:**  
Providers stack multiple modifiers on bundled codes 99053, 99056, 99058, 99060 attempting to force payment

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|
| 99053, 99056, 99058, 99060 | Inline |

**3. Modifiers Misused:**  
59, XE, 25, 57

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Provider adds multiple modifiers like 59-XE or 25-57 to bundled codes hoping system will process payment

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F17 | 99058 | Distinct separate service | Force payment on bundled code |


---

## Summary Tables

### Denial Rules Summary (Sorted by Severity)
| Severity | Rule ID | Denial Code | Description | Key Condition |
|----------|---------|-------------|-------------|---------------|
| 🔴 CRITICAL | AHW-001 | AHW-BUNDLE | Non-Reimbursable After Hours Codes | ALWAYS_DENIED |
| 🔴 CRITICAL | AHW-002 | AHW-PROV-TYPE | Non-Primary Care Provider Restricti... | NON_PRIMARY_CARE_PROVIDER |
| 🔴 CRITICAL | AHW-003 | AHW-NON-PAR | Non-Participating Provider Restrict... | NON_PARTICIPATING_PROVIDER |
| 🔴 CRITICAL | AHW-004 | AHW-POS-INVALID | Invalid Place of Service Restrictio... | INVALID_PLACE_OF_SERVICE |
| 🔴 CRITICAL | AHW-005 | AHW-NO-BASIC | 99050 Without Basic Service | SAME_DAY |
| 🔴 CRITICAL | AHW-006 | AHW-NO-ACUTE | 99051 Without Acute Care Service | SAME_DAY |
| 🔴 CRITICAL | AHW-008 | AHW-FACILITY-POS | Facility Place of Service Restricti... | FACILITY_PLACE_OF_SERVICE |
| 🔴 CRITICAL | AHW-009 | AHW-MULT-SAME-DAY | Multiple After Hours Codes Same Day | SAME_DAY |
| 🔴 CRITICAL | AHW-010 | AHW-NON-CMS-POS | Non-CMS Compliant POS Code | INVALID_POS_FORMAT |
| 🟢 LOW | AHW-007 | AHW-PREV-MED | 99051 With Preventive Medicine Code | SAME_DAY |

### Fraud Tactics Summary (Sorted by Risk)
| Risk | Tactic ID | Tactic Name |
|------|-----------|-------------|
| 🔴 HIGH | AHW-FT001 | Specialty Code Manipulation |
| 🔴 HIGH | AHW-FT002 | Place of Service Code Swapping |
| 🔴 HIGH | AHW-FT004 | Acute Care Service Fabrication |
| 🔴 HIGH | AHW-FT005 | Non-Participating Provider Shell Game |
| 🔴 HIGH | AHW-FT008 | Regular Hours Misrepresentation |
| 🔴 HIGH | AHW-FT011 | Credential Misrepresentation |
| 🔴 HIGH | AHW-FT013 | Holiday/Weekend Fabrication |
| 🔴 HIGH | AHW-FT014 | Urgent Care Center Misrepresentation |
| 🔴 HIGH | AHW-FT016 | Cross-State Licensing Fraud |
| 🔴 HIGH | AHW-FT018 | Emergency Department Billing Fraud |
| 🔴 HIGH | AHW-FT019 | Retroactive After Hours Documentation |
| 🟡 MEDIUM | AHW-FT003 | Phantom Basic Service Billing |
| 🟡 MEDIUM | AHW-FT006 | Bundled Code Unbundling with Modifiers |
| 🟡 MEDIUM | AHW-FT007 | Date Splitting for Multiple After Hours |
| 🟡 MEDIUM | AHW-FT009 | Multiple Provider Same Encounter |
| 🟡 MEDIUM | AHW-FT010 | Telemedicine POS Manipulation |
| 🟡 MEDIUM | AHW-FT012 | Service Level Upcoding |
| 🟡 MEDIUM | AHW-FT015 | Preventive to Acute Conversion |
| 🟡 MEDIUM | AHW-FT020 | Satellite Office POS Manipulation |
| 🟢 LOW | AHW-FT017 | Modifier Stacking for Bundled Codes |

---

## Attachments


---

*Generated by Pattern Discovery Agent on 2026-01-30 13:36:11*