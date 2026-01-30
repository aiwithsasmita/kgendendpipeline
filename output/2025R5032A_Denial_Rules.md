# Age-Based Codes Policy - Denial Rules & Fraud Tactics

**Policy Number:** 2025R5032A  
**Generated:** 2026-01-30 13:39  

---

## Policy Summary

UnitedHealthcare Age-Based Codes Policy that restricts CPT and HCPCS codes based on patient age at date of service. Codes have specific age ranges and claims are denied if patient age falls outside the designated range.

---

## Code Reference Tables

### Inline Codes (from policy text)
| Code | Type |
|------|------|
| 99384 | CPT |
| 99385 | CPT |
| 99386 | CPT |
| 99387 | CPT |
| Q4039 | HCPCS |


---

## DENIAL RULES

### CRITICAL SEVERITY - Must Implement
*These rules are explicitly stated as denial triggers in the policy text.*

---

### RULE AGE-001: Patient Age Outside Code Designation Range
**Severity:** 🔴 CRITICAL

**1. Denial Code Description:**  
`AGE-RANGE-INVALID` - Claims denied when patient's age on date of service falls outside the age range designated for the submitted CPT or HCPCS code

**2. CPT/HCPCS Codes Required:**
| Codes | Source |
|-------|--------|
| 99385, Q4039 | Inline (policy text) |

**3. Modifiers:**  
No modifiers can override age restrictions

**4. Other Codes/ICD:**  
N/A - applies to all age-based codes

**5. Denial Conditions:**
- PATIENT_AGE_OUTSIDE_RANGE
- DATE_OF_SERVICE

**6. Detection Logic:**  
IF patient_age_on_DOS NOT BETWEEN code_min_age AND code_max_age THEN DENY

**7. Simulated Claims:**

| Claim | DOS | Code | Result |
|-------|-----|------|--------|
| CLM-001 | 2025-01-15 | 99385 | **PAID** |
| CLM-002 | 2025-01-15 | 99385 | **DENIED: AGE-RANGE-INVALID** |

---

### RULE AGE-002: Pediatric Code for Adult Patient
**Severity:** 🔴 CRITICAL

**1. Denial Code Description:**  
`AGE-PEDIATRIC-ADULT` - Pediatric-designated codes (age 10 and younger) submitted for patients over the maximum age limit

**2. CPT/HCPCS Codes Required:**
| Codes | Source |
|-------|--------|
| Q4039 | Inline (policy text) |

**3. Modifiers:**  
No modifiers can override age restrictions

**4. Other Codes/ICD:**  
All pediatric-designated codes

**5. Denial Conditions:**
- PATIENT_AGE_EXCEEDS_PEDIATRIC_LIMIT

**6. Detection Logic:**  
IF code_designation = 'PEDIATRIC' AND patient_age > code_max_age THEN DENY

**7. Simulated Claims:**

| Claim | DOS | Code | Result |
|-------|-----|------|--------|
| CLM-003 | 2025-01-15 | Q4039 | **PAID** |
| CLM-004 | 2025-01-15 | Q4039 | **DENIED: AGE-PEDIATRIC-ADULT** |

---

### RULE AGE-003: Adult Code for Pediatric Patient
**Severity:** 🔴 CRITICAL

**1. Denial Code Description:**  
`AGE-ADULT-PEDIATRIC` - Adult-designated codes submitted for patients below the minimum age requirement

**2. CPT/HCPCS Codes Required:**
| Codes | Source |
|-------|--------|
| 99385 | Inline (policy text) |

**3. Modifiers:**  
No modifiers can override age restrictions

**4. Other Codes/ICD:**  
All adult-designated codes

**5. Denial Conditions:**
- PATIENT_AGE_BELOW_ADULT_MINIMUM

**6. Detection Logic:**  
IF code_designation = 'ADULT' AND patient_age < code_min_age THEN DENY

**7. Simulated Claims:**

| Claim | DOS | Code | Result |
|-------|-----|------|--------|
| CLM-005 | 2025-01-15 | 99385 | **PAID** |
| CLM-006 | 2025-01-15 | 99385 | **DENIED: AGE-ADULT-PEDIATRIC** |

---

### RULE AGE-004: Age Calculated on Wrong Date
**Severity:** 🔴 CRITICAL

**1. Denial Code Description:**  
`AGE-CALC-ERROR` - Patient age must be calculated based on date of service, not claim submission date or other dates

**2. CPT/HCPCS Codes Required:**
| Codes | Source |
|-------|--------|

**3. Modifiers:**  
N/A

**4. Other Codes/ICD:**  
All age-based codes

**5. Denial Conditions:**
- AGE_CALCULATION_DATE_ERROR

**6. Detection Logic:**  
IF age_calculation_date != date_of_service THEN DENY

**7. Simulated Claims:**

| Claim | DOS | Code | Result |
|-------|-----|------|--------|
| CLM-007 | 2025-01-15 | 99385 | **PAID** |
| CLM-008 | 2025-01-15 | 99385 | **DENIED: AGE-CALC-ERROR** |

---

### RULE AGE-005: Missing Patient Date of Birth
**Severity:** 🔴 CRITICAL

**1. Denial Code Description:**  
`AGE-DOB-MISSING` - Claims denied when patient date of birth is missing or invalid, preventing age verification for age-based codes

**2. CPT/HCPCS Codes Required:**
| Codes | Source |
|-------|--------|

**3. Modifiers:**  
N/A

**4. Other Codes/ICD:**  
All age-based codes

**5. Denial Conditions:**
- MISSING_DOB
- INVALID_DOB

**6. Detection Logic:**  
IF patient_DOB IS NULL OR patient_DOB IS INVALID THEN DENY

**7. Simulated Claims:**

| Claim | DOS | Code | Result |
|-------|-----|------|--------|
| CLM-009 | 2025-01-15 | 99385 | **PAID** |
| CLM-010 | 2025-01-15 | 99385 | **DENIED: AGE-DOB-MISSING** |

---

### RULE AGE-006: Future Date of Birth
**Severity:** 🔴 CRITICAL

**1. Denial Code Description:**  
`AGE-DOB-FUTURE` - Claims denied when patient date of birth is in the future relative to date of service

**2. CPT/HCPCS Codes Required:**
| Codes | Source |
|-------|--------|

**3. Modifiers:**  
N/A

**4. Other Codes/ICD:**  
All age-based codes

**5. Denial Conditions:**
- DOB_AFTER_DOS

**6. Detection Logic:**  
IF patient_DOB > date_of_service THEN DENY

**7. Simulated Claims:**

| Claim | DOS | Code | Result |
|-------|-----|------|--------|
| CLM-011 | 2025-01-15 | Q4039 | **PAID** |
| CLM-012 | 2025-01-15 | Q4039 | **DENIED: AGE-DOB-FUTURE** |

---

### RULE AGE-008: Inappropriate Age-Based Code Resubmission
**Severity:** 🔴 CRITICAL

**1. Denial Code Description:**  
`AGE-RESUBMIT-INVALID` - Resubmitted claims denied when the same inappropriate age-based code is used instead of correcting to the appropriate age-based code

**2. CPT/HCPCS Codes Required:**
| Codes | Source |
|-------|--------|

**3. Modifiers:**  
N/A

**4. Other Codes/ICD:**  
All age-based codes

**5. Denial Conditions:**
- RESUBMISSION_SAME_INVALID_CODE

**6. Detection Logic:**  
IF claim_type = 'RESUBMISSION' AND original_denial_reason = 'AGE_INVALID' AND current_code = original_code THEN DENY

**7. Simulated Claims:**

| Claim | DOS | Code | Result |
|-------|-----|------|--------|
| CLM-015 | 2025-01-15 | 99386 | **PAID** |
| CLM-016 | 2025-01-15 | 99385 | **DENIED: AGE-RESUBMIT-INVALID** |

---

### RULE AGE-009: Age Range Boundary Violation
**Severity:** 🔴 CRITICAL

**1. Denial Code Description:**  
`AGE-BOUNDARY-VIOLATION` - Claims denied when patient age is exactly at the boundary but outside the inclusive range (e.g., 17 years 11 months for 18+ code)

**2. CPT/HCPCS Codes Required:**
| Codes | Source |
|-------|--------|
| 99385 | Inline (policy text) |

**3. Modifiers:**  
N/A

**4. Other Codes/ICD:**  
All age-based codes with specific ranges

**5. Denial Conditions:**
- AGE_BOUNDARY_EXCLUSIVE

**6. Detection Logic:**  
IF patient_age_exact < code_min_age OR patient_age_exact > code_max_age THEN DENY

**7. Simulated Claims:**

| Claim | DOS | Code | Result |
|-------|-----|------|--------|
| CLM-017 | 2025-01-15 | 99385 | **PAID** |
| CLM-018 | 2025-01-15 | 99385 | **DENIED: AGE-BOUNDARY-VIOLATION** |

---

### RULE AGE-010: Non-Age-Based Code Submitted as Age-Based
**Severity:** 🔴 CRITICAL

**1. Denial Code Description:**  
`AGE-NON-AGE-CODE` - Claims denied when non-age-based codes are incorrectly processed through age-based edits or submitted with age restrictions

**2. CPT/HCPCS Codes Required:**
| Codes | Source |
|-------|--------|

**3. Modifiers:**  
N/A

**4. Other Codes/ICD:**  
Codes not in age-based list

**5. Denial Conditions:**
- CODE_NOT_AGE_BASED

**6. Detection Logic:**  
IF code NOT IN age_based_codes_list AND age_edit_applied = TRUE THEN DENY

**7. Simulated Claims:**

| Claim | DOS | Code | Result |
|-------|-----|------|--------|
| CLM-019 | 2025-01-15 | 99213 | **PAID** |
| CLM-020 | 2025-01-15 | 99213 | **DENIED: AGE-NON-AGE-CODE** |

---

### LOW SEVERITY - Nice to Have
*These rules are inferred or provide additional validation.*

---

### RULE AGE-007: Age-Based Code Without Age Verification
**Severity:** 🟢 LOW

**1. Denial Code Description:**  
`AGE-VERIFY-FAIL` - Claims denied when age-based codes are submitted but age verification process fails or is incomplete

**2. CPT/HCPCS Codes Required:**
| Codes | Source |
|-------|--------|

**3. Modifiers:**  
N/A

**4. Other Codes/ICD:**  
All age-based codes

**5. Denial Conditions:**
- AGE_VERIFICATION_FAILED

**6. Detection Logic:**  
IF code IN age_based_codes AND age_verification_status = 'FAILED' THEN DENY

**7. Simulated Claims:**

| Claim | DOS | Code | Result |
|-------|-----|------|--------|
| CLM-013 | 2025-01-15 | 99385 | **PAID** |
| CLM-014 | 2025-01-15 | 99385 | **DENIED: AGE-VERIFY-FAIL** |


---

## FRAUD TACTICS / EXPLOITATION PATTERNS

### HIGH RISK - Priority Detection
*These tactics have significant financial impact and should be prioritized for detection.*

---

### TACTIC AGE-FT001: Age Manipulation Documentation Fraud
**Risk Level:** 🔴 HIGH RISK

**1. Description:**  
Provider falsifies patient date of birth in medical records or claims to make patient appear within age range for higher-paying codes

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|
| 99385, Q4039 | Inline |

**3. Modifiers Misused:**  
None

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Provider changes DOB in system to make 17-year-old appear 18+ for adult preventive codes or makes adult appear pediatric for specialized pediatric procedures

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F1 | 99385 | Adult preventive visit | Bill higher-paying adult code for minor |

---

### TACTIC AGE-FT002: Date of Service Manipulation
**Risk Level:** 🔴 HIGH RISK

**1. Description:**  
Provider backdates or advances date of service to make patient age fall within required range for specific codes

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|
| 99385 | Inline |

**3. Modifiers Misused:**  
None

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Provider changes DOS to patient's 18th birthday or later to use adult codes, or backdates to before 18th birthday for pediatric codes

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F2 | 99385 | Adult preventive visit | Manipulate age calculation |

---

### TACTIC AGE-FT004: Split Billing Across Age Transition
**Risk Level:** 🔴 HIGH RISK

**1. Description:**  
Provider splits single service across multiple dates around patient's birthday to bill both pediatric and adult codes

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|
| 99384, 99385 | Inline |

**3. Modifiers Misused:**  
None

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Provider bills pediatric code day before 18th birthday and adult code day after, claiming two separate visits for one service

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F4A | 99384 | Pediatric preventive | Double bill around birthday |
| CLM-F4B | 99385 | Adult preventive | Double bill around birthday |

---

### TACTIC AGE-FT005: Family Member Identity Swapping
**Risk Level:** 🔴 HIGH RISK

**1. Description:**  
Provider uses family member's information (parent/child) to bill age-appropriate codes for inappropriate patient

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|
| Q4039 | Inline |

**3. Modifiers Misused:**  
None

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Provider uses child's member ID and DOB to bill pediatric codes for adult services, or vice versa

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F5 | Q4039 | Pediatric procedure | Use child's eligibility for adult |

---

### TACTIC AGE-FT006: Phantom Age-Appropriate Patients
**Risk Level:** 🔴 HIGH RISK

**1. Description:**  
Provider creates fictional patients with appropriate ages to bill age-restricted codes

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|

**3. Modifiers Misused:**  
None

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Provider fabricates patient records with DOBs that perfectly match age requirements for high-value age-restricted procedures

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F6 | 99385 | Adult preventive | Bill for non-existent patient |

---

### TACTIC AGE-FT009: Provider Type Manipulation
**Risk Level:** 🔴 HIGH RISK

**1. Description:**  
Provider changes specialty or provider type to access age-restricted codes not available to their actual specialty

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|

**3. Modifiers Misused:**  
None

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Provider enrolls as pediatrician to access pediatric-only codes or changes NPI specialty to match age-restricted procedure requirements

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F9 | Q4039 | Pediatric procedure | Access pediatric-only codes |

---

### TACTIC AGE-FT011: Multiple Provider Age Shopping
**Risk Level:** 🔴 HIGH RISK

**1. Description:**  
Provider network coordinates to bill same patient under different provider NPIs with manipulated ages for maximum reimbursement

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|

**3. Modifiers Misused:**  
None

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Different providers in same practice bill same patient with different reported ages to access various age-restricted high-value codes

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F11A | 99384 | Pediatric visit | Access pediatric rates |
| CLM-F11B | 99385 | Adult visit | Double billing |

---

### TACTIC AGE-FT013: Retroactive Age Correction Fraud
**Risk Level:** 🔴 HIGH RISK

**1. Description:**  
Provider retroactively changes patient demographics in system after services rendered to match age requirements for higher-paying codes

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|

**3. Modifiers Misused:**  
None

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Provider waits until after service delivery to modify patient DOB in EHR system, then bills age-appropriate codes based on falsified age

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F13 | 99385 | Corrected demographics | Retroactive age manipulation |

---

### MEDIUM RISK - Standard Detection
*These tactics should be monitored as part of routine fraud detection.*

---

### TACTIC AGE-FT003: Code Substitution Without Age Verification
**Risk Level:** 🟡 MEDIUM RISK

**1. Description:**  
Provider systematically uses higher-paying age-inappropriate codes hoping automated systems won't catch age mismatches

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|
| 99385, 99386, 99387 | Inline |

**3. Modifiers Misused:**  
None

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Provider always bills highest-paying age bracket codes regardless of patient age, counting on system failures or manual review delays

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F3 | 99387 | Preventive visit | Bill highest-paying age bracket |

---

### TACTIC AGE-FT007: Modifier Abuse to Override Age Edits
**Risk Level:** 🟡 MEDIUM RISK

**1. Description:**  
Provider inappropriately uses modifiers attempting to bypass age restrictions, claiming special circumstances

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|
| 99385 | Inline |

**3. Modifiers Misused:**  
59, XE, XP, XS, XU, 25

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Provider adds unbundling or distinct service modifiers claiming age restrictions don't apply due to 'special circumstances'

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F7 | 99385 | Distinct service despite age | Override age restriction |

---

### TACTIC AGE-FT008: Corrected Claim Fraud
**Risk Level:** 🟡 MEDIUM RISK

**1. Description:**  
Provider submits corrected claims with different inappropriate age-based codes instead of truly appropriate codes

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|
| 99385, 99386, 99387 | Inline |

**3. Modifiers Misused:**  
None

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
After denial for age mismatch, provider resubmits with different high-paying age-inappropriate code hoping for different outcome

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F8 | XXXXX | Corrected claim | Try different inappropriate code |

---

### TACTIC AGE-FT010: Bundled Service Age Manipulation
**Risk Level:** 🟡 MEDIUM RISK

**1. Description:**  
Provider unbundles age-appropriate services and rebundles with age-inappropriate codes for higher reimbursement

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|

**3. Modifiers Misused:**  
59, XE

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Provider separates components of age-appropriate bundled service and recombines with higher-paying age-inappropriate codes

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F10 | 99385 | Distinct adult service | Higher reimbursement through age manipulation |

---

### TACTIC AGE-FT012: Diagnosis Code Age Manipulation
**Risk Level:** 🟡 MEDIUM RISK

**1. Description:**  
Provider uses age-specific diagnosis codes that don't match patient's actual age to support inappropriate age-based procedure codes

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|

**3. Modifiers Misused:**  
None

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Provider pairs adult procedure codes with pediatric diagnosis codes or vice versa to create documentation supporting age manipulation

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F12 | XXXXX | Age-appropriate diagnosis supports procedure | Create false documentation trail |

---

### TACTIC AGE-FT014: Cross-State Age Verification Avoidance
**Risk Level:** 🟡 MEDIUM RISK

**1. Description:**  
Provider submits claims in states with different age verification systems or less stringent age edit controls

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|

**3. Modifiers Misused:**  
None

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Provider identifies states or payers with weaker age verification systems and submits age-inappropriate claims there

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F14 | 99385 | Cross-state billing | Avoid age verification |

---

### TACTIC AGE-FT015: Emergency/Urgent Care Age Override Fraud
**Risk Level:** 🟡 MEDIUM RISK

**1. Description:**  
Provider falsely claims emergency or urgent circumstances to justify using age-inappropriate codes

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|

**3. Modifiers Misused:**  
25, 57

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Provider adds emergency-related modifiers or uses emergency codes claiming age restrictions don't apply in urgent situations

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F15 | 99385 | Emergency override of age restriction | Bypass age edits with false emergency claim |


---

## Summary Tables

### Denial Rules Summary (Sorted by Severity)
| Severity | Rule ID | Denial Code | Description | Key Condition |
|----------|---------|-------------|-------------|---------------|
| 🔴 CRITICAL | AGE-001 | AGE-RANGE-INVALID | Patient Age Outside Code Designatio... | PATIENT_AGE_OUTSIDE_RANGE |
| 🔴 CRITICAL | AGE-002 | AGE-PEDIATRIC-ADULT | Pediatric Code for Adult Patient | PATIENT_AGE_EXCEEDS_PEDIATRIC_LIMIT |
| 🔴 CRITICAL | AGE-003 | AGE-ADULT-PEDIATRIC | Adult Code for Pediatric Patient | PATIENT_AGE_BELOW_ADULT_MINIMUM |
| 🔴 CRITICAL | AGE-004 | AGE-CALC-ERROR | Age Calculated on Wrong Date | AGE_CALCULATION_DATE_ERROR |
| 🔴 CRITICAL | AGE-005 | AGE-DOB-MISSING | Missing Patient Date of Birth | MISSING_DOB |
| 🔴 CRITICAL | AGE-006 | AGE-DOB-FUTURE | Future Date of Birth | DOB_AFTER_DOS |
| 🔴 CRITICAL | AGE-008 | AGE-RESUBMIT-INVALID | Inappropriate Age-Based Code Resubm... | RESUBMISSION_SAME_INVALID_CODE |
| 🔴 CRITICAL | AGE-009 | AGE-BOUNDARY-VIOLATION | Age Range Boundary Violation | AGE_BOUNDARY_EXCLUSIVE |
| 🔴 CRITICAL | AGE-010 | AGE-NON-AGE-CODE | Non-Age-Based Code Submitted as Age... | CODE_NOT_AGE_BASED |
| 🟢 LOW | AGE-007 | AGE-VERIFY-FAIL | Age-Based Code Without Age Verifica... | AGE_VERIFICATION_FAILED |

### Fraud Tactics Summary (Sorted by Risk)
| Risk | Tactic ID | Tactic Name |
|------|-----------|-------------|
| 🔴 HIGH | AGE-FT001 | Age Manipulation Documentation Fraud |
| 🔴 HIGH | AGE-FT002 | Date of Service Manipulation |
| 🔴 HIGH | AGE-FT004 | Split Billing Across Age Transition |
| 🔴 HIGH | AGE-FT005 | Family Member Identity Swapping |
| 🔴 HIGH | AGE-FT006 | Phantom Age-Appropriate Patients |
| 🔴 HIGH | AGE-FT009 | Provider Type Manipulation |
| 🔴 HIGH | AGE-FT011 | Multiple Provider Age Shopping |
| 🔴 HIGH | AGE-FT013 | Retroactive Age Correction Fraud |
| 🟡 MEDIUM | AGE-FT003 | Code Substitution Without Age Verification |
| 🟡 MEDIUM | AGE-FT007 | Modifier Abuse to Override Age Edits |
| 🟡 MEDIUM | AGE-FT008 | Corrected Claim Fraud |
| 🟡 MEDIUM | AGE-FT010 | Bundled Service Age Manipulation |
| 🟡 MEDIUM | AGE-FT012 | Diagnosis Code Age Manipulation |
| 🟡 MEDIUM | AGE-FT014 | Cross-State Age Verification Avoidance |
| 🟡 MEDIUM | AGE-FT015 | Emergency/Urgent Care Age Override Fraud |

---

## Attachments


---

*Generated by Pattern Discovery Agent on 2026-01-30 13:39:45*