# Ambulance Policy - Denial Rules & Fraud Tactics

**Policy Number:** 2026R0123A  
**Generated:** 2026-01-30 11:41  

---

## Policy Summary

UnitedHealthcare ambulance reimbursement policy covering provider eligibility, origin/destination modifiers, bundled services, inpatient overlap restrictions, and ALS2 level requirements for ambulance transportation services.

---

## Code Reference Tables

### Inline Codes (from policy text)
| Code | Type |
|------|------|
| A0021 | HCPCS |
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

### Ambulance Bundled Codes List
*Source: [kg\attachments\2026R0123A\ambulance_bundled_codes_list.csv](kg\attachments\2026R0123A\ambulance_bundled_codes_list.csv)*

| Code | Type |
|------|------|
| E0424 | HCPCS |
| E0431 | HCPCS |
| E0434 | HCPCS |


---

## DENIAL RULES

---

### RULE AMB-001: Non-Ambulance Supplier Restriction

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
- SAME_TIN

**6. Detection Logic:**  
IF bundled_code AND ambulance_transport_code exist for same patient, same DOS, same TIN THEN DENY bundled_code

**7. Simulated Claims:**

| Claim | DOS | Code | Result |
|-------|-----|------|--------|
| CLM-007 | 2025-01-15 | A0427 | **PAID** |
| CLM-008 | 2025-01-15 | E0424 | **DENIED: AMB-BUNDLE-SAME** |

---

### RULE AMB-005: Inpatient Overlap HH/DH/HD Modifiers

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
- FACILITY_TRANSPORT

**6. Detection Logic:**  
IF modifier IN ['HH','DH','HD'] AND DOS between (admit_date+1) and (discharge_date-1) THEN DENY

**7. Simulated Claims:**

| Claim | DOS | Code | Result |
|-------|-----|------|--------|
| CLM-009 | 2025-01-16 | XXXXX | **DENIED: AMB-INPT-OVERLAP** |
| CLM-010 | 2025-01-15 | XXXXX | **PAID** |

---

### RULE AMB-006: ALS2 Insufficient Medication Administrations

**1. Denial Code Description:**  
`AMB-ALS2-MED-COUNT` - ALS2 level requires at least three separate medication administrations (excluding crystalloid fluids) OR qualifying ALS2 procedure. Insufficient medications without procedure will be denied.

**2. CPT/HCPCS Codes Required:**
| Codes | Source |
|-------|--------|
| A0433 | Inline (policy text) |

**3. Modifiers:**  
Any valid ambulance modifier

**4. Other Codes/ICD:**  
Documentation of medication administrations or ALS2 procedures

**5. Denial Conditions:**
- INSUFFICIENT_MEDICATIONS
- NO_ALS2_PROCEDURE

**6. Detection Logic:**  
IF code = A0433 AND medication_count < 3 AND no_als2_procedure THEN DENY

**7. Simulated Claims:**

| Claim | DOS | Code | Result |
|-------|-----|------|--------|
| CLM-011 | 2025-01-15 | A0433 | **DENIED: AMB-ALS2-MED-COUNT** |
| CLM-012 | 2025-01-15 | A0433 | **PAID** |

---

### RULE AMB-007: ALS2 Missing Required Procedure Documentation

**1. Denial Code Description:**  
`AMB-ALS2-PROC-DOC` - ALS2 claims with fewer than 3 medications must document at least one qualifying ALS2 procedure (defibrillation, intubation, central line, pacing, chest decompression, surgical airway, intraosseous line).

**2. CPT/HCPCS Codes Required:**
| Codes | Source |
|-------|--------|
| A0433 | Inline (policy text) |

**3. Modifiers:**  
Any valid ambulance modifier

**4. Other Codes/ICD:**  
ALS2 procedure documentation

**5. Denial Conditions:**
- MISSING_PROCEDURE_DOCUMENTATION

**6. Detection Logic:**  
IF code = A0433 AND medication_count < 3 AND als2_procedure_documented = false THEN DENY

**7. Simulated Claims:**

| Claim | DOS | Code | Result |
|-------|-----|------|--------|
| CLM-013 | 2025-01-15 | A0433 | **DENIED: AMB-ALS2-PROC-DOC** |
| CLM-014 | 2025-01-15 | A0433 | **PAID** |

---

### RULE AMB-008: Invalid Modifier Combination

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
- INVALID_MODIFIER_COMBINATION

**6. Detection Logic:**  
IF code IN ambulance_transport_codes AND modifier NOT IN approved_combinations THEN DENY

**7. Simulated Claims:**

| Claim | DOS | Code | Result |
|-------|-----|------|--------|
| CLM-015 | 2025-01-15 | A0427 | **DENIED: AMB-MOD-INVALID** |
| CLM-016 | 2025-01-15 | A0427 | **PAID** |

---

### RULE AMB-009: Physician Ambulance Code Restriction

**1. Denial Code Description:**  
`AMB-PHYS-RESTRICT` - Physicians riding in ambulance must report non-ambulance service codes (e.g., CPT 92950 for CPR), not ambulance transportation codes.

**2. CPT/HCPCS Codes Required:**
| Codes | Source |
|-------|--------|
| A0021, A0225, A0380, A0390, A0420, A0425, A0426, A0427, A0428, A0429... | Inline (policy text) |

**3. Modifiers:**  
N/A - Provider type restriction

**4. Other Codes/ICD:**  
Should use CPT codes like 92950

**5. Denial Conditions:**
- PHYSICIAN_PROVIDER

**6. Detection Logic:**  
IF provider_type = 'Physician' AND code IN ambulance_transport_codes THEN DENY

**7. Simulated Claims:**

| Claim | DOS | Code | Result |
|-------|-----|------|--------|
| CLM-017 | 2025-01-15 | A0427 | **DENIED: AMB-PHYS-RESTRICT** |
| CLM-018 | 2025-01-15 | 92950 | **PAID** |

---

### RULE AMB-010: Crystalloid Fluid Exclusion ALS2

**1. Denial Code Description:**  
`AMB-ALS2-CRYSTAL` - For ALS2 medication count, crystalloid fluids are excluded. Only non-crystalloid medications count toward the required three administrations.

**2. CPT/HCPCS Codes Required:**
| Codes | Source |
|-------|--------|
| A0433 | Inline (policy text) |

**3. Modifiers:**  
Any valid ambulance modifier

**4. Other Codes/ICD:**  
Medication administration documentation

**5. Denial Conditions:**
- CRYSTALLOID_ONLY

**6. Detection Logic:**  
IF code = A0433 AND non_crystalloid_medications < 3 AND no_als2_procedure THEN DENY

**7. Simulated Claims:**

| Claim | DOS | Code | Result |
|-------|-----|------|--------|
| CLM-019 | 2025-01-15 | A0433 | **DENIED: AMB-ALS2-CRYSTAL** |
| CLM-020 | 2025-01-15 | A0433 | **PAID** |

---

### RULE AMB-011: Duplicate Transport Same Day Same Patient

**1. Denial Code Description:**  
`AMB-DUP-TRANSPORT` - Multiple ambulance transport codes for same patient on same day by same provider will result in denial of subsequent claims unless different trip circumstances documented.

**2. CPT/HCPCS Codes Required:**
| Codes | Source |
|-------|--------|
| A0021, A0225, A0380, A0390, A0420, A0425, A0426, A0427, A0428, A0429... | Inline (policy text) |

**3. Modifiers:**  
Different origin/destination modifiers may indicate separate trips

**4. Other Codes/ICD:**  
N/A

**5. Denial Conditions:**
- SAME_DAY
- SAME_PATIENT
- SAME_PROVIDER

**6. Detection Logic:**  
IF multiple ambulance_transport_codes for same patient, same DOS, same provider THEN DENY subsequent

**7. Simulated Claims:**

| Claim | DOS | Code | Result |
|-------|-----|------|--------|
| CLM-021 | 2025-01-15 | A0427 | **PAID** |
| CLM-022 | 2025-01-15 | A0428 | **DENIED: AMB-DUP-TRANSPORT** |

---

### RULE AMB-012: Emergency Room Physician Ambulance Code

**1. Denial Code Description:**  
`AMB-ER-RESTRICT` - Emergency room physicians specifically cannot bill ambulance codes and must use appropriate CPT codes for services rendered.

**2. CPT/HCPCS Codes Required:**
| Codes | Source |
|-------|--------|
| A0021, A0225, A0380, A0390, A0420, A0425, A0426, A0427, A0428, A0429... | Inline (policy text) |

**3. Modifiers:**  
N/A - Provider specialty restriction

**4. Other Codes/ICD:**  
Should use appropriate CPT codes

**5. Denial Conditions:**
- ER_PHYSICIAN_PROVIDER

**6. Detection Logic:**  
IF provider_specialty = 'Emergency Medicine' AND code IN ambulance_transport_codes THEN DENY

**7. Simulated Claims:**

| Claim | DOS | Code | Result |
|-------|-----|------|--------|
| CLM-023 | 2025-01-15 | A0427 | **DENIED: AMB-ER-RESTRICT** |
| CLM-024 | 2025-01-15 | A0427 | **PAID** |

---

### RULE AMB-013: Missing Federal Tax ID Match

**1. Denial Code Description:**  
`AMB-TIN-MISMATCH` - Same Ambulance Supplier is defined by same specialty and same Federal Tax ID. Bundling rules apply only within same TIN.

**2. CPT/HCPCS Codes Required:**
| Codes | Source |
|-------|--------|
| E0424, E0431, E0434 | [Ambulance Bundled Codes List](kg\attachments\2026R0123A\ambulance_bundled_codes_list.csv) |

**3. Modifiers:**  
N/A - TIN verification

**4. Other Codes/ICD:**  
Federal Tax Identification Number

**5. Denial Conditions:**
- MISSING_TIN
- INVALID_TIN

**6. Detection Logic:**  
IF ambulance_code AND missing_valid_TIN THEN DENY

**7. Simulated Claims:**

| Claim | DOS | Code | Result |
|-------|-----|------|--------|
| CLM-025 | 2025-01-15 | A0427 | **DENIED: AMB-TIN-MISMATCH** |
| CLM-026 | 2025-01-15 | A0427 | **PAID** |

---

### RULE AMB-014: ALS1 Missing Assessment or Intervention

**1. Denial Code Description:**  
`AMB-ALS1-REQ` - ALS1 level requires either ALS Assessment or at least one ALS Intervention. Claims without either will be denied.

**2. CPT/HCPCS Codes Required:**
| Codes | Source |
|-------|--------|
| A0432 | Inline (policy text) |

**3. Modifiers:**  
Any valid ambulance modifier

**4. Other Codes/ICD:**  
ALS Assessment or ALS Intervention documentation

**5. Denial Conditions:**
- NO_ALS_ASSESSMENT
- NO_ALS_INTERVENTION

**6. Detection Logic:**  
IF code = A0432 AND no_als_assessment AND no_als_intervention THEN DENY

**7. Simulated Claims:**

| Claim | DOS | Code | Result |
|-------|-----|------|--------|
| CLM-027 | 2025-01-15 | A0432 | **DENIED: AMB-ALS1-REQ** |
| CLM-028 | 2025-01-15 | A0432 | **PAID** |

---

### RULE AMB-015: BLS Staffing Requirements

**1. Denial Code Description:**  
`AMB-BLS-STAFF` - BLS ambulances must be staffed by at least two people with at least one certified EMT-Basic. Insufficient staffing documentation will result in denial.

**2. CPT/HCPCS Codes Required:**
| Codes | Source |
|-------|--------|
| A0429 | Inline (policy text) |

**3. Modifiers:**  
Any valid ambulance modifier

**4. Other Codes/ICD:**  
EMT certification documentation

**5. Denial Conditions:**
- INSUFFICIENT_STAFFING
- NO_EMT_BASIC

**6. Detection Logic:**  
IF code = A0429 AND (staff_count < 2 OR no_emt_basic_certified) THEN DENY

**7. Simulated Claims:**

| Claim | DOS | Code | Result |
|-------|-----|------|--------|
| CLM-029 | 2025-01-15 | A0429 | **DENIED: AMB-BLS-STAFF** |
| CLM-030 | 2025-01-15 | A0429 | **PAID** |


---

## FRAUD TACTICS / EXPLOITATION PATTERNS

---

### TACTIC AMB-FT001: Provider Type Misrepresentation

**1. Description:**  
Non-ambulance providers falsely register as ambulance suppliers or use ambulance supplier NPIs to bill ambulance codes.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|
| A0427, A0428, A0429, A0432, A0433 | Inline |

**3. Modifiers Misused:**  
RH, SH, HR

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Emergency physicians or other providers obtain ambulance supplier credentials or use borrowed NPIs to bill high-value ambulance transport codes.

**Risk Level:** HIGH

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F1 | A0433 | ALS2 transport | Maximize revenue using ambulance rates |

---

### TACTIC AMB-FT002: Modifier Manipulation

**1. Description:**  
Using invalid or inappropriate modifiers to bypass edits or inflate reimbursement rates.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|
| A0427, A0428, A0433 | Inline |

**3. Modifiers Misused:**  
XX, ZZ, XH, HX

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Providers use non-existent modifiers or place X in wrong position hoping automated systems won't catch invalid combinations.

**Risk Level:** MEDIUM

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F2 | A0433 | Intermediate stop first | Bypass modifier validation |

---

### TACTIC AMB-FT003: Unbundling Oxygen and Supplies

**1. Description:**  
Billing bundled services separately by using different dates or different provider NPIs within same organization.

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
Bill ambulance transport on one day and oxygen/supplies on adjacent day, or use different NPIs within same TIN to avoid bundling edits.

**Risk Level:** HIGH

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F3A | A0427 | N/A | N/A |
| CLM-F3B | E0424 | Next day oxygen | Unbundle included service |

---

### TACTIC AMB-FT004: Inpatient Date Manipulation

**1. Description:**  
Manipulating ambulance service dates or inpatient admission/discharge dates to avoid overlap restrictions.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|
| A0427, A0428 | Inline |

**3. Modifiers Misused:**  
HH, DH, HD

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Backdate ambulance service to admission date or discharge date, or manipulate inpatient dates to create artificial gaps.

**Risk Level:** HIGH

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F4 | XXXXX | Admission date transport | Avoid overlap restriction |

---

### TACTIC AMB-FT005: ALS2 Medication Inflation

**1. Description:**  
Falsely documenting three or more medication administrations or fabricating ALS2 procedures to justify higher reimbursement.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|
| A0433 | Inline |

**3. Modifiers Misused:**  
RH, SH

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Document phantom medication pushes or claim crystalloid fluids as qualifying medications, or fabricate procedures like intubation.

**Risk Level:** HIGH

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F5 | A0433 | Multiple drug administrations | Upcode from ALS1 to ALS2 |

---

### TACTIC AMB-FT006: Multiple Trip Fabrication

**1. Description:**  
Billing multiple ambulance transports for same patient on same day by claiming separate trips or emergencies.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|
| A0427, A0428, A0429 | Inline |

**3. Modifiers Misused:**  
RH, HR, SH, HS

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Use different origin/destination modifiers to make it appear as separate legitimate trips when only one transport occurred.

**Risk Level:** HIGH

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F6A | A0427 | Residence to hospital | N/A |
| CLM-F6B | A0428 | Return trip | Double bill same transport |

---

### TACTIC AMB-FT007: Cross-Provider Bundling Avoidance

**1. Description:**  
Using different TINs or provider NPIs within same organization to avoid bundling restrictions.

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
Bill transport under one TIN and bundled services under related TIN to circumvent same-provider bundling rules.

**Risk Level:** MEDIUM

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F7A | A0427 | Transport service | N/A |
| CLM-F7B | E0424 | Different provider oxygen | Avoid bundling edit |

---

### TACTIC AMB-FT008: Upcoding Service Level

**1. Description:**  
Billing higher level ambulance service (ALS2 instead of BLS) without meeting clinical requirements.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|
| A0429, A0432, A0433 | Inline |

**3. Modifiers Misused:**  
RH, SH

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Bill ALS2 (A0433) for basic transport by fabricating medication administrations or procedures, or bill ALS1 without assessment/intervention.

**Risk Level:** HIGH

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F8 | XXXXX | Fabricated intubation | Higher reimbursement rate |

---

### TACTIC AMB-FT009: Phantom Trip Billing

**1. Description:**  
Billing for ambulance transports that never occurred or billing for same transport multiple times with different modifiers.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|
| A0427, A0428, A0433 | Inline |

**3. Modifiers Misused:**  
RH, SH, HH, DH

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Create false documentation for non-existent transports or bill same transport with multiple modifier combinations.

**Risk Level:** HIGH

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F9 | A0433 | Emergency scene transport | Bill for non-existent service |

---

### TACTIC AMB-FT010: Crystalloid Medication Misrepresentation

**1. Description:**  
Counting crystalloid fluids toward ALS2 medication requirement or misrepresenting fluid types as non-crystalloid.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|
| A0433 | Inline |

**3. Modifiers Misused:**  
RH, SH

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Document saline or lactated ringers as qualifying medications or falsely claim they administered non-crystalloid drugs.

**Risk Level:** MEDIUM

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F10 | A0433 | Multiple medication administrations | Use excluded crystalloids to meet requirement |

---

### TACTIC AMB-FT011: Modifier Sequence Gaming

**1. Description:**  
Using valid but inappropriate modifier combinations to maximize reimbursement or avoid restrictions.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|
| A0427, A0428 | Inline |

**3. Modifiers Misused:**  
DX, PX, RX, SX

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Use intermediate stop modifiers (X in second position) inappropriately to justify higher mileage or additional charges.

**Risk Level:** MEDIUM

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F11 | A0427 | Stop at physician office | Inflate mileage charges |

---

### TACTIC AMB-FT012: Documentation Fabrication ALS Procedures

**1. Description:**  
Creating false documentation for ALS2 procedures like defibrillation, intubation, or central lines that were never performed.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|
| A0433 | Inline |

**3. Modifiers Misused:**  
RH, SH

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Fabricate medical records showing advanced procedures to justify ALS2 billing when only basic transport occurred.

**Risk Level:** HIGH

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F12 | A0433 | ALS2 procedure performed | Justify highest level billing |

---

### TACTIC AMB-FT013: Split Billing Across Dates

**1. Description:**  
Splitting single ambulance service across multiple dates to avoid bundling or duplicate service edits.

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
Bill transport on one date and related services on adjacent dates, or split single transport into multiple date entries.

**Risk Level:** MEDIUM

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F13A | A0427 | Transport service | N/A |
| CLM-F13B | E0431 | Next day oxygen | Avoid same-day bundling |

---

### TACTIC AMB-FT014: Staffing Requirement Falsification

**1. Description:**  
Falsifying EMT certification or staffing levels to meet BLS/ALS requirements while billing higher service levels.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|
| A0429, A0432, A0433 | Inline |

**3. Modifiers Misused:**  
RH, SH

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Use fake EMT certifications or claim adequate staffing when using unqualified personnel, then bill for services requiring certified staff.

**Risk Level:** HIGH

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F14 | A0432 | ALS1 qualified crew | Bill ALS without qualified staff |

---

### TACTIC AMB-FT015: Facility Transport Timing Manipulation

**1. Description:**  
Manipulating timing of facility-to-facility transports to avoid inpatient overlap restrictions.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|
| A0427, A0428 | Inline |

**3. Modifiers Misused:**  
HH, DH, HD

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Coordinate with facilities to adjust documented admission/discharge times or transport times to create artificial gaps.

**Risk Level:** HIGH

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F15 | XXXXX | Pre-admission transport | Avoid inpatient overlap rule |

---

### TACTIC AMB-FT016: Duplicate Billing Different Modifiers

**1. Description:**  
Billing same transport multiple times using different origin/destination modifier combinations.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|
| A0427, A0428 | Inline |

**3. Modifiers Misused:**  
RH, HR, SH, HS, HH

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Submit multiple claims for same transport using different modifier combinations hoping some will be paid.

**Risk Level:** MEDIUM

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F16A | A0427 | Residence to hospital | N/A |
| CLM-F16B | A0427 | Scene to hospital | Double bill same service |

---

### TACTIC AMB-FT017: Non-Qualifying Medication Counting

**1. Description:**  
Counting routine medications, crystalloids, or non-IV medications toward ALS2 three-medication requirement.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|
| A0433 | Inline |

**3. Modifiers Misused:**  
RH, SH

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Include oral medications, topical treatments, or crystalloid fluids in medication count to reach three-administration threshold.

**Risk Level:** MEDIUM

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F17 | A0433 | Three medications given | Use non-qualifying meds to meet requirement |

---

### TACTIC AMB-FT018: Phantom Patient Creation

**1. Description:**  
Creating fake patient identities to bill for non-existent ambulance transports or to avoid duplicate service edits.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|
| A0427, A0428, A0433 | Inline |

**3. Modifiers Misused:**  
RH, SH, HH

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Use fake patient information to bill multiple transports or to make duplicate services appear as separate patients.

**Risk Level:** HIGH

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F18 | A0433 | ALS2 transport | Bill for non-existent patient |

---

### TACTIC AMB-FT019: Procedure Code Substitution

**1. Description:**  
Billing ambulance codes when should be billing procedure codes (like physicians billing A codes instead of CPT codes).

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|
| A0427, A0433 | Inline |

**3. Modifiers Misused:**  
RH

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Physicians or other providers bill ambulance transport codes instead of appropriate CPT codes for higher reimbursement.

**Risk Level:** HIGH

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F19 | A0433 | Transport service | Higher ambulance rates vs CPR code |

---

### TACTIC AMB-FT020: Bundled Service Rebilling

**1. Description:**  
Rebilling bundled services under different provider specialties or with unbundling modifiers.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|
| A0427 | Inline |
| E0424, E0431, E0434 | [Ambulance Bundled Codes List](kg\attachments\2026R0123A\ambulance_bundled_codes_list.csv) |

**3. Modifiers Misused:**  
59, XE, XP, XS, XU

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Use unbundling modifiers or different provider types to bill oxygen, supplies, and other bundled services separately.

**Risk Level:** MEDIUM

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F20 | E0424 | Distinct service | Unbundle included oxygen service |

---

### TACTIC AMB-FT021: Geographic Modifier Manipulation

**1. Description:**  
Using inappropriate origin/destination combinations to maximize mileage reimbursement or avoid restrictions.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|
| A0427, A0428 | Inline |

**3. Modifiers Misused:**  
DD, SS, II

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Use distant facility codes or multiple transfer points to inflate mileage charges or justify higher service levels.

**Risk Level:** MEDIUM

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F21 | A0427 | Facility to facility | Maximize mileage reimbursement |

---

### TACTIC AMB-FT022: Assessment Documentation Fraud

**1. Description:**  
Fabricating ALS assessments or interventions to justify ALS1 billing when only BLS service was provided.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|
| A0432 | Inline |

**3. Modifiers Misused:**  
RH, SH

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Create false documentation of ALS assessments or interventions to justify higher level billing.

**Risk Level:** HIGH

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F22 | A0432 | ALS1 level service | Upcode from BLS |

---

### TACTIC AMB-FT023: TIN Switching Scheme

**1. Description:**  
Using multiple TINs within same organization to avoid bundling rules and duplicate service edits.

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
Register multiple TINs for same ambulance service and alternate billing to avoid same-provider restrictions.

**Risk Level:** HIGH

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F23A | A0427 | Transport | N/A |
| CLM-F23B | E0424 | Different TIN oxygen | Avoid bundling via TIN switching |


---

## Summary Tables

### Denial Rules Summary
| Rule ID | Denial Code | Description | Key Condition |
|---------|-------------|-------------|---------------|
| AMB-001 | AMB-PROV-INELIG | Non-Ambulance Supplier Restriction | NON_AMBULANCE_PROVIDER |
| AMB-002 | AMB-MOD-MISSING | Missing Origin/Destination Modifier | MISSING_MODIFIER |
| AMB-003 | AMB-MOD-X-POS | Invalid X Modifier Position | X_FIRST_POSITION |
| AMB-004 | AMB-BUNDLE-SAME | Bundled Services Same Day Same Provider | SAME_DAY |
| AMB-005 | AMB-INPT-OVERLAP | Inpatient Overlap HH/DH/HD Modifiers | INPATIENT_OVERLAP |
| AMB-006 | AMB-ALS2-MED-COUNT | ALS2 Insufficient Medication Administrat... | INSUFFICIENT_MEDICATIONS |
| AMB-007 | AMB-ALS2-PROC-DOC | ALS2 Missing Required Procedure Document... | MISSING_PROCEDURE_DOCUMENTATION |
| AMB-008 | AMB-MOD-INVALID | Invalid Modifier Combination | INVALID_MODIFIER_COMBINATION |
| AMB-009 | AMB-PHYS-RESTRICT | Physician Ambulance Code Restriction | PHYSICIAN_PROVIDER |
| AMB-010 | AMB-ALS2-CRYSTAL | Crystalloid Fluid Exclusion ALS2 | CRYSTALLOID_ONLY |
| AMB-011 | AMB-DUP-TRANSPORT | Duplicate Transport Same Day Same Patien... | SAME_DAY |
| AMB-012 | AMB-ER-RESTRICT | Emergency Room Physician Ambulance Code | ER_PHYSICIAN_PROVIDER |
| AMB-013 | AMB-TIN-MISMATCH | Missing Federal Tax ID Match | MISSING_TIN |
| AMB-014 | AMB-ALS1-REQ | ALS1 Missing Assessment or Intervention | NO_ALS_ASSESSMENT |
| AMB-015 | AMB-BLS-STAFF | BLS Staffing Requirements | INSUFFICIENT_STAFFING |

### Fraud Tactics Summary
| Tactic ID | Tactic Name | Risk Level |
|-----------|-------------|------------|
| AMB-FT001 | Provider Type Misrepresentation | HIGH |
| AMB-FT002 | Modifier Manipulation | MEDIUM |
| AMB-FT003 | Unbundling Oxygen and Supplies | HIGH |
| AMB-FT004 | Inpatient Date Manipulation | HIGH |
| AMB-FT005 | ALS2 Medication Inflation | HIGH |
| AMB-FT006 | Multiple Trip Fabrication | HIGH |
| AMB-FT007 | Cross-Provider Bundling Avoidance | MEDIUM |
| AMB-FT008 | Upcoding Service Level | HIGH |
| AMB-FT009 | Phantom Trip Billing | HIGH |
| AMB-FT010 | Crystalloid Medication Misrepresentation | MEDIUM |
| AMB-FT011 | Modifier Sequence Gaming | MEDIUM |
| AMB-FT012 | Documentation Fabrication ALS Procedures | HIGH |
| AMB-FT013 | Split Billing Across Dates | MEDIUM |
| AMB-FT014 | Staffing Requirement Falsification | HIGH |
| AMB-FT015 | Facility Transport Timing Manipulation | HIGH |
| AMB-FT016 | Duplicate Billing Different Modifiers | MEDIUM |
| AMB-FT017 | Non-Qualifying Medication Counting | MEDIUM |
| AMB-FT018 | Phantom Patient Creation | HIGH |
| AMB-FT019 | Procedure Code Substitution | HIGH |
| AMB-FT020 | Bundled Service Rebilling | MEDIUM |
| AMB-FT021 | Geographic Modifier Manipulation | MEDIUM |
| AMB-FT022 | Assessment Documentation Fraud | HIGH |
| AMB-FT023 | TIN Switching Scheme | HIGH |

---

## Attachments

- [Ambulance Bundled Codes List](kg\attachments\2026R0123A\ambulance_bundled_codes_list.csv) - A comprehensive list of medical equipment and supply codes that are bundled with ambulance transport services and cannot be billed separately. This attachment identifies HCPCS codes for oxygen equipment and other medical supplies that are considered included in ambulance transport reimbursement.

---

*Generated by Pattern Discovery Agent on 2026-01-30 11:41:19*