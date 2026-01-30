# Acupuncture Policy - Denial Rules & Fraud Tactics

**Policy Number:** 2025R6006A  
**Generated:** 2026-01-30 13:25  

---

## Policy Summary

UnitedHealthcare acupuncture reimbursement policy defining time-based billing requirements, unit limits, bundled supplies, electrical stimulation restrictions, and E/M service criteria for CPT codes 97810-97814 and S8930.

---

## Code Reference Tables

### Inline Codes (from policy text)
| Code | Type |
|------|------|
| 97014 | CPT |
| 97032 | CPT |
| 97810 | CPT |
| 97811 | CPT |
| 97813 | CPT |
| 97814 | CPT |
| 99201 | CPT |
| 99202 | CPT |
| 99203 | CPT |
| 99204 | CPT |
| 99205 | CPT |
| 99211 | CPT |
| 99212 | CPT |
| 99213 | CPT |
| 99214 | CPT |
| 99215 | CPT |
| A4212 | HCPCS |
| A4215 | HCPCS |
| G0283 | HCPCS |
| S8930 | HCPCS |


---

## DENIAL RULES

### CRITICAL SEVERITY - Must Implement
*These rules are explicitly stated as denial triggers in the policy text.*

---

### RULE ACU-001: Multiple Initial Acupuncture Codes Same Day
**Severity:** 🔴 CRITICAL

**1. Denial Code Description:**  
`ACU-MULT-INIT` - Only one initial CPT code (97810 or 97813) should be reported per day. Cannot bill both initial codes on same date of service.

**2. CPT/HCPCS Codes Required:**
| Codes | Source |
|-------|--------|
| 97810, 97813 | Inline (policy text) |

**3. Modifiers:**  
No modifier overrides this restriction

**4. Other Codes/ICD:**  
N/A

**5. Denial Conditions:**
- SAME_DAY
- SAME_PATIENT
- MULTIPLE_INITIAL_CODES

**6. Detection Logic:**  
Count codes 97810 and 97813 for same patient on same DOS. If count > 1, deny subsequent initial code.

**7. Simulated Claims:**

| Claim | DOS | Code | Result |
|-------|-----|------|--------|
| CLM-001 | 2025-01-15 | 97810 | **PAID** |
| CLM-002 | 2025-01-15 | 97813 | **DENIED: ACU-MULT-INIT** |

---

### RULE ACU-002: Maximum Units Per Day Exceeded - 97810
**Severity:** 🔴 CRITICAL

**1. Denial Code Description:**  
`ACU-MAX-UNITS-97810` - CPT Code 97810 has MFD Value 1 - maximum 1 unit allowed per date of service.

**2. CPT/HCPCS Codes Required:**
| Codes | Source |
|-------|--------|
| 97810 | Inline (policy text) |

**3. Modifiers:**  
No modifier allows additional units

**4. Other Codes/ICD:**  
N/A

**5. Denial Conditions:**
- SAME_DAY
- SAME_PATIENT
- UNITS_EXCEED_MFD

**6. Detection Logic:**  
If units for 97810 > 1 on same DOS, deny excess units.

**7. Simulated Claims:**

| Claim | DOS | Code | Result |
|-------|-----|------|--------|
| CLM-001 | 2025-01-15 | 97810 | **PAID** |
| CLM-002 | 2025-01-15 | 97810 | **DENIED: ACU-MAX-UNITS-97810** |

---

### RULE ACU-003: Maximum Units Per Day Exceeded - 97811
**Severity:** 🔴 CRITICAL

**1. Denial Code Description:**  
`ACU-MAX-UNITS-97811` - CPT Code 97811 has MFD Value 2 - maximum 2 units allowed per date of service.

**2. CPT/HCPCS Codes Required:**
| Codes | Source |
|-------|--------|
| 97811 | Inline (policy text) |

**3. Modifiers:**  
No modifier allows additional units

**4. Other Codes/ICD:**  
N/A

**5. Denial Conditions:**
- SAME_DAY
- SAME_PATIENT
- UNITS_EXCEED_MFD

**6. Detection Logic:**  
If units for 97811 > 2 on same DOS, deny excess units.

**7. Simulated Claims:**

| Claim | DOS | Code | Result |
|-------|-----|------|--------|
| CLM-001 | 2025-01-15 | 97811 | **PAID** |
| CLM-002 | 2025-01-15 | 97811 | **DENIED: ACU-MAX-UNITS-97811** |

---

### RULE ACU-004: Maximum Units Per Day Exceeded - 97813
**Severity:** 🔴 CRITICAL

**1. Denial Code Description:**  
`ACU-MAX-UNITS-97813` - CPT Code 97813 has MFD Value 1 - maximum 1 unit allowed per date of service.

**2. CPT/HCPCS Codes Required:**
| Codes | Source |
|-------|--------|
| 97813 | Inline (policy text) |

**3. Modifiers:**  
No modifier allows additional units

**4. Other Codes/ICD:**  
N/A

**5. Denial Conditions:**
- SAME_DAY
- SAME_PATIENT
- UNITS_EXCEED_MFD

**6. Detection Logic:**  
If units for 97813 > 1 on same DOS, deny excess units.

**7. Simulated Claims:**

| Claim | DOS | Code | Result |
|-------|-----|------|--------|
| CLM-001 | 2025-01-15 | 97813 | **PAID** |
| CLM-002 | 2025-01-15 | 97813 | **DENIED: ACU-MAX-UNITS-97813** |

---

### RULE ACU-005: Maximum Units Per Day Exceeded - 97814
**Severity:** 🔴 CRITICAL

**1. Denial Code Description:**  
`ACU-MAX-UNITS-97814` - CPT Code 97814 has MFD Value 2 - maximum 2 units allowed per date of service.

**2. CPT/HCPCS Codes Required:**
| Codes | Source |
|-------|--------|
| 97814 | Inline (policy text) |

**3. Modifiers:**  
No modifier allows additional units

**4. Other Codes/ICD:**  
N/A

**5. Denial Conditions:**
- SAME_DAY
- SAME_PATIENT
- UNITS_EXCEED_MFD

**6. Detection Logic:**  
If units for 97814 > 2 on same DOS, deny excess units.

**7. Simulated Claims:**

| Claim | DOS | Code | Result |
|-------|-----|------|--------|
| CLM-001 | 2025-01-15 | 97814 | **PAID** |
| CLM-002 | 2025-01-15 | 97814 | **DENIED: ACU-MAX-UNITS-97814** |

---

### RULE ACU-006: Maximum Units Per Day Exceeded - S8930
**Severity:** 🔴 CRITICAL

**1. Denial Code Description:**  
`ACU-MAX-UNITS-S8930` - CPT Code S8930 has MFD Value 3 - maximum 3 units allowed per date of service.

**2. CPT/HCPCS Codes Required:**
| Codes | Source |
|-------|--------|
| S8930 | Inline (policy text) |

**3. Modifiers:**  
No modifier allows additional units

**4. Other Codes/ICD:**  
N/A

**5. Denial Conditions:**
- SAME_DAY
- SAME_PATIENT
- UNITS_EXCEED_MFD

**6. Detection Logic:**  
If units for S8930 > 3 on same DOS, deny excess units.

**7. Simulated Claims:**

| Claim | DOS | Code | Result |
|-------|-----|------|--------|
| CLM-001 | 2025-01-15 | S8930 | **PAID** |
| CLM-002 | 2025-01-15 | S8930 | **DENIED: ACU-MAX-UNITS-S8930** |

---

### RULE ACU-007: Bundled Needle Supplies with Acupuncture
**Severity:** 🔴 CRITICAL

**1. Denial Code Description:**  
`ACU-NEEDLE-BUNDLED` - Needles (A4212 and A4215) are included in acupuncture service and will be denied if submitted in addition to acupuncture service.

**2. CPT/HCPCS Codes Required:**
| Codes | Source |
|-------|--------|
| A4212, A4215, 97810, 97811, 97813, 97814, S8930 | Inline (policy text) |

**3. Modifiers:**  
No modifier allows separate billing

**4. Other Codes/ICD:**  
N/A

**5. Denial Conditions:**
- SAME_DAY
- SAME_PATIENT
- ACUPUNCTURE_WITH_NEEDLES

**6. Detection Logic:**  
If A4212 or A4215 billed same day as any acupuncture code (97810, 97811, 97813, 97814, S8930), deny needle codes.

**7. Simulated Claims:**

| Claim | DOS | Code | Result |
|-------|-----|------|--------|
| CLM-001 | 2025-01-15 | 97810 | **PAID** |
| CLM-002 | 2025-01-15 | A4212 | **DENIED: ACU-NEEDLE-BUNDLED** |

---

### RULE ACU-008: Electrical Stimulation with Electrical Acupuncture - 97014
**Severity:** 🔴 CRITICAL

**1. Denial Code Description:**  
`ACU-ELEC-STIM-BUNDLED-97014` - Electrical stimulation 97014 should not be reported with electrical acupuncture codes 97813, 97814, S8930 as these are mutually exclusive procedures.

**2. CPT/HCPCS Codes Required:**
| Codes | Source |
|-------|--------|
| 97014, 97813, 97814, S8930 | Inline (policy text) |

**3. Modifiers:**  
Modifier may allow if service is distinctly separate and documented

**4. Other Codes/ICD:**  
N/A

**5. Denial Conditions:**
- SAME_DAY
- SAME_PATIENT
- MUTUALLY_EXCLUSIVE

**6. Detection Logic:**  
If 97014 billed same day as 97813, 97814, or S8930 without appropriate modifier, deny 97014.

**7. Simulated Claims:**

| Claim | DOS | Code | Result |
|-------|-----|------|--------|
| CLM-001 | 2025-01-15 | 97813 | **PAID** |
| CLM-002 | 2025-01-15 | 97014 | **DENIED: ACU-ELEC-STIM-BUNDLED-97014** |

---

### RULE ACU-009: Electrical Stimulation with Electrical Acupuncture - 97032
**Severity:** 🔴 CRITICAL

**1. Denial Code Description:**  
`ACU-ELEC-STIM-BUNDLED-97032` - Electrical stimulation 97032 should not be reported with electrical acupuncture codes 97813, 97814, S8930 as these are mutually exclusive procedures.

**2. CPT/HCPCS Codes Required:**
| Codes | Source |
|-------|--------|
| 97032, 97813, 97814, S8930 | Inline (policy text) |

**3. Modifiers:**  
Modifier may allow if service is distinctly separate and documented

**4. Other Codes/ICD:**  
N/A

**5. Denial Conditions:**
- SAME_DAY
- SAME_PATIENT
- MUTUALLY_EXCLUSIVE

**6. Detection Logic:**  
If 97032 billed same day as 97813, 97814, or S8930 without appropriate modifier, deny 97032.

**7. Simulated Claims:**

| Claim | DOS | Code | Result |
|-------|-----|------|--------|
| CLM-001 | 2025-01-15 | 97814 | **PAID** |
| CLM-002 | 2025-01-15 | 97032 | **DENIED: ACU-ELEC-STIM-BUNDLED-97032** |

---

### RULE ACU-010: G0283 Bundled with Electrical Acupuncture
**Severity:** 🔴 CRITICAL

**1. Denial Code Description:**  
`ACU-G0283-BUNDLED` - Acupuncture codes 97813, 97814 and S8930 are considered inclusive to G0283.

**2. CPT/HCPCS Codes Required:**
| Codes | Source |
|-------|--------|
| G0283, 97813, 97814, S8930 | Inline (policy text) |

**3. Modifiers:**  
No modifier allows separate billing

**4. Other Codes/ICD:**  
N/A

**5. Denial Conditions:**
- SAME_DAY
- SAME_PATIENT
- INCLUSIVE_CODES

**6. Detection Logic:**  
If G0283 billed same day as 97813, 97814, or S8930, deny G0283.

**7. Simulated Claims:**

| Claim | DOS | Code | Result |
|-------|-----|------|--------|
| CLM-001 | 2025-01-15 | 97813 | **PAID** |
| CLM-002 | 2025-01-15 | G0283 | **DENIED: ACU-G0283-BUNDLED** |

---

### MEDIUM SEVERITY - Should Implement
*These rules are derived from policy requirements and definitions.*

---

### RULE ACU-012: Time-Based Billing Without Face-to-Face Contact
**Severity:** 🟡 MEDIUM

**1. Denial Code Description:**  
`ACU-TIME-INVALID` - Acupuncture services must be based on 15-minute increments of personal face-to-face contact with patient, not duration of needle placement or time in exam room.

**2. CPT/HCPCS Codes Required:**
| Codes | Source |
|-------|--------|
| 97810, 97811, 97813, 97814, S8930 | Inline (policy text) |

**3. Modifiers:**  
N/A

**4. Other Codes/ICD:**  
N/A

**5. Denial Conditions:**
- DOCUMENTATION_REVIEW
- INSUFFICIENT_FACE_TO_FACE_TIME

**6. Detection Logic:**  
Review documentation to verify face-to-face time supports billed units. Deny if time away from patient counted toward service time.

**7. Simulated Claims:**

| Claim | DOS | Code | Result |
|-------|-----|------|--------|
| CLM-001 | 2025-01-15 | 97811 | **PAID** |
| CLM-002 | 2025-01-15 | 97811 | **DENIED: ACU-TIME-INVALID** |

---

### RULE ACU-013: Non-Qualified Provider Type
**Severity:** 🟡 MEDIUM

**1. Denial Code Description:**  
`ACU-PROVIDER-TYPE` - Acupuncture services must be performed by qualified health care professionals as defined by state licensing and UnitedHealthcare credentialing requirements.

**2. CPT/HCPCS Codes Required:**
| Codes | Source |
|-------|--------|
| 97810, 97811, 97813, 97814, S8930 | Inline (policy text) |

**3. Modifiers:**  
N/A

**4. Other Codes/ICD:**  
N/A

**5. Denial Conditions:**
- PROVIDER_TYPE_RESTRICTION
- LICENSING_REQUIREMENT

**6. Detection Logic:**  
Verify provider NPI is credentialed for acupuncture services and has appropriate state licensing.

**7. Simulated Claims:**

| Claim | DOS | Code | Result |
|-------|-----|------|--------|
| CLM-001 | 2025-01-15 | 97810 | **PAID** |
| CLM-002 | 2025-01-15 | 97810 | **DENIED: ACU-PROVIDER-TYPE** |

---

### LOW SEVERITY - Nice to Have
*These rules are inferred or provide additional validation.*

---

### RULE ACU-011: E/M Service Without Significant Separate Service
**Severity:** 🟢 LOW

**1. Denial Code Description:**  
`ACU-EM-NOT-SEPARATE` - E/M service may only be reported with acupuncture if patient's condition requires significant, separately identifiable E/M service above and beyond usual pre/post-service work.

**2. CPT/HCPCS Codes Required:**
| Codes | Source |
|-------|--------|
| 99201, 99202, 99203, 99204, 99205, 99211, 99212, 99213, 99214, 99215... | Inline (policy text) |

**3. Modifiers:**  
Modifier 25 required to indicate separate service

**4. Other Codes/ICD:**  
N/A

**5. Denial Conditions:**
- SAME_DAY
- SAME_PATIENT
- MISSING_MODIFIER_25

**6. Detection Logic:**  
If E/M code billed same day as acupuncture code without modifier 25, deny E/M code.

**7. Simulated Claims:**

| Claim | DOS | Code | Result |
|-------|-----|------|--------|
| CLM-001 | 2025-01-15 | 97810 | **PAID** |
| CLM-002 | 2025-01-15 | 99213 | **DENIED: ACU-EM-NOT-SEPARATE** |

---

### RULE ACU-014: Insufficient Documentation for Service
**Severity:** 🟢 LOW

**1. Denial Code Description:**  
`ACU-INSUFFICIENT-DOC` - Acupuncture services require documentation of assessment, treatment plan, needle placement, patient response, and time spent in face-to-face contact.

**2. CPT/HCPCS Codes Required:**
| Codes | Source |
|-------|--------|
| 97810, 97811, 97813, 97814, S8930 | Inline (policy text) |

**3. Modifiers:**  
N/A

**4. Other Codes/ICD:**  
N/A

**5. Denial Conditions:**
- DOCUMENTATION_REVIEW
- MISSING_REQUIRED_ELEMENTS

**6. Detection Logic:**  
Review documentation for required elements: assessment, treatment plan, needle placement details, patient response, face-to-face time.

**7. Simulated Claims:**

| Claim | DOS | Code | Result |
|-------|-----|------|--------|
| CLM-001 | 2025-01-15 | 97810 | **PAID** |
| CLM-002 | 2025-01-15 | 97810 | **DENIED: ACU-INSUFFICIENT-DOC** |

---

### RULE ACU-015: Invalid Code Combination - Initial Without Add-on
**Severity:** 🟢 LOW

**1. Denial Code Description:**  
`ACU-INVALID-COMBO` - Add-on codes 97811 and 97814 cannot be billed without corresponding initial codes 97810 or 97813 respectively on same date of service.

**2. CPT/HCPCS Codes Required:**
| Codes | Source |
|-------|--------|
| 97811, 97814, 97810, 97813 | Inline (policy text) |

**3. Modifiers:**  
N/A

**4. Other Codes/ICD:**  
N/A

**5. Denial Conditions:**
- SAME_DAY
- SAME_PATIENT
- MISSING_INITIAL_CODE

**6. Detection Logic:**  
If 97811 billed without 97810 on same DOS, or 97814 billed without 97813 on same DOS, deny add-on code.

**7. Simulated Claims:**

| Claim | DOS | Code | Result |
|-------|-----|------|--------|
| CLM-001 | 2025-01-15 | 97810 | **PAID** |
| CLM-001 | 2025-01-15 | 97811 | **PAID** |
| CLM-002 | 2025-01-16 | 97811 | **DENIED: ACU-INVALID-COMBO** |


---

## FRAUD TACTICS / EXPLOITATION PATTERNS

### HIGH RISK - Priority Detection
*These tactics have significant financial impact and should be prioritized for detection.*

---

### TACTIC ACU-FT001: Multiple Initial Code Billing Across Providers
**Risk Level:** 🔴 HIGH RISK

**1. Description:**  
Provider bills both initial codes 97810 and 97813 on same day using different NPIs within same practice to circumvent single initial code rule.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|
| 97810, 97813 | Inline |

**3. Modifiers Misused:**  
None

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Split billing between different NPIs in same TIN or affiliated practices to make it appear as separate services.

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F1 | 97810 | Initial acupuncture | Maximize revenue |
| CLM-F1 | 97813 | Different provider | Circumvent single initial rule |

---

### TACTIC ACU-FT002: Unit Inflation Through Time Manipulation
**Risk Level:** 🔴 HIGH RISK

**1. Description:**  
Provider inflates billable units by counting non-face-to-face time such as needle placement duration or time patient spends alone in room.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|
| 97811, 97814, S8930 | Inline |

**3. Modifiers Misused:**  
None

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Document total time in room rather than actual face-to-face contact time to justify higher unit counts.

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F2 | 97811 | Patient in room 30 minutes | Only 15 minutes face-to-face |

---

### TACTIC ACU-FT004: Electrical Stimulation Unbundling
**Risk Level:** 🔴 HIGH RISK

**1. Description:**  
Provider bills electrical stimulation codes 97014/97032 with electrical acupuncture using inappropriate modifiers claiming separate body parts.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|
| 97014, 97032, 97813, 97814 | Inline |

**3. Modifiers Misused:**  
59, XE, XP, XS, XU

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Use anatomical modifiers or claim different body regions to justify separate billing of mutually exclusive services.

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F4 | 97813 | Electrical acupuncture back | Primary service |
| CLM-F4 | 97014 | Electrical stim different area | Same treatment area |

---

### TACTIC ACU-FT005: E/M Service Upcoding Without Separate Service
**Risk Level:** 🔴 HIGH RISK

**1. Description:**  
Provider bills E/M codes with acupuncture using modifier 25 without providing significant separate evaluation beyond normal pre/post service work.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|
| 99213, 99214, 99215 | Inline |

**3. Modifiers Misused:**  
25

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Add modifier 25 to routine E/M and document minimal additional assessment to justify separate billing.

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F5 | 97810 | Acupuncture treatment | Primary service |
| CLM-F5 | 99213 | Separate evaluation | Routine pre-service work |

---

### TACTIC ACU-FT007: Phantom Face-to-Face Time Documentation
**Risk Level:** 🔴 HIGH RISK

**1. Description:**  
Provider fabricates documentation of face-to-face time that never occurred to justify higher unit billing.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|
| 97811, 97814, S8930 | Inline |

**3. Modifiers Misused:**  
None

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Create false documentation showing extended face-to-face contact when actual contact was minimal or non-existent.

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F7 | S8930 | 45 minutes face-to-face documented | Actual time was 15 minutes |

---

### TACTIC ACU-FT009: Credential Misrepresentation
**Risk Level:** 🔴 HIGH RISK

**1. Description:**  
Non-qualified provider performs acupuncture services but bills under qualified provider's NPI or misrepresents credentials.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|
| 97810, 97811, 97813, 97814, S8930 | Inline |

**3. Modifiers Misused:**  
None

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Use licensed acupuncturist's NPI for services performed by unlicensed staff or misrepresent provider qualifications.

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F9 | 97810 | Acupuncture by licensed provider | Service by unqualified staff |

---

### TACTIC ACU-FT013: Phantom Patient Services
**Risk Level:** 🔴 HIGH RISK

**1. Description:**  
Provider bills acupuncture services for patients who never received treatment or were not present.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|
| 97810, 97811, 97813, 97814, S8930 | Inline |

**3. Modifiers Misused:**  
None

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Create false patient encounters and documentation for services never rendered to generate fraudulent revenue.

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F13 | 97810 | Acupuncture treatment provided | No patient encounter occurred |

---

### TACTIC ACU-FT014: Upcoding Service Complexity
**Risk Level:** 🔴 HIGH RISK

**1. Description:**  
Provider bills higher complexity acupuncture codes or electrical stimulation when simpler services were provided.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|
| 97813, 97814, S8930 | Inline |

**3. Modifiers Misused:**  
None

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Bill electrical acupuncture codes when only manual acupuncture was performed, or bill S8930 when simpler codes appropriate.

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F14 | 97813 | Electrical acupuncture | Higher reimbursement |

---

### TACTIC ACU-FT015: Backdating Services
**Risk Level:** 🔴 HIGH RISK

**1. Description:**  
Provider backdates acupuncture services to previous dates to circumvent daily limits or create separate billing opportunities.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|
| 97810, 97813 | Inline |

**3. Modifiers Misused:**  
None

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Change dates of service on claims to spread services across multiple days and bill multiple initial codes.

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F15 | 97810 | Service on 1/14 | Circumvent same-day restrictions |

---

### TACTIC ACU-FT017: Cross-Provider Coordination Fraud
**Risk Level:** 🔴 HIGH RISK

**1. Description:**  
Multiple providers coordinate to bill complementary services that should be bundled, splitting revenue inappropriately.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|
| 97810, 97014, 99213 | Inline |

**3. Modifiers Misused:**  
25

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Coordinate between acupuncturist, physical therapist, and physician to bill overlapping services for same patient encounter.

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F17 | 97810 | Acupuncture | Coordinated billing |
| CLM-F17 | 97014 | Electrical stim | Same treatment |
| CLM-F17 | 99213 | Separate E/M | Routine assessment |

---

### TACTIC ACU-FT020: Rendering Provider Switching
**Risk Level:** 🔴 HIGH RISK

**1. Description:**  
Provider switches rendering provider NPIs mid-treatment to reset daily limits or bill additional initial codes.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|
| 97810, 97813 | Inline |

**3. Modifiers Misused:**  
None

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Change rendering provider NPI during same encounter to make it appear as separate initial services.

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F20 | 97810 | Initial by provider 1 | Same encounter |
| CLM-F20 | 97813 | Initial by provider 2 | Same treatment session |

---

### MEDIUM RISK - Standard Detection
*These tactics should be monitored as part of routine fraud detection.*

---

### TACTIC ACU-FT003: Needle Supply Unbundling
**Risk Level:** 🟡 MEDIUM RISK

**1. Description:**  
Provider bills needle supplies A4212/A4215 separately from acupuncture service using different dates or modifier manipulation.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|
| A4212, A4215 | Inline |

**3. Modifiers Misused:**  
59, XE, XP, XS

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Use unbundling modifiers or bill supplies on adjacent dates claiming they were for separate services.

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F3 | 97810 | Acupuncture service | Primary service |
| CLM-F3 | A4212 | Separate needle service | Unbundle included supply |

---

### TACTIC ACU-FT006: Split Billing Across Dates
**Risk Level:** 🟡 MEDIUM RISK

**1. Description:**  
Provider splits single acupuncture session across multiple dates to bill multiple initial codes or exceed unit limits.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|
| 97810, 97813 | Inline |

**3. Modifiers Misused:**  
None

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Document same treatment session on consecutive days to circumvent daily limits and bill multiple initial codes.

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F6 | 97810 | Initial acupuncture day 1 | Single session split |
| CLM-F6 | 97813 | Initial electrical acupuncture day 2 | Same session continued |

---

### TACTIC ACU-FT008: Add-on Code Billing Without Initial
**Risk Level:** 🟡 MEDIUM RISK

**1. Description:**  
Provider bills add-on codes 97811 or 97814 without corresponding initial codes by using different dates or providers.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|
| 97811, 97814 | Inline |

**3. Modifiers Misused:**  
None

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Bill add-on codes independently by separating from initial codes temporally or across different NPIs.

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F8 | 97811 | Additional acupuncture time | No initial code billed |

---

### TACTIC ACU-FT010: G0283 Double Billing
**Risk Level:** 🟡 MEDIUM RISK

**1. Description:**  
Provider bills G0283 separately from electrical acupuncture codes despite being inclusive, using modifiers or different dates.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|
| G0283, 97813, 97814, S8930 | Inline |

**3. Modifiers Misused:**  
59, XE

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Claim G0283 represents different service or use unbundling modifiers to justify separate billing.

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F10 | 97813 | Electrical acupuncture | Primary service |
| CLM-F10 | G0283 | Separate electrical stimulation | Inclusive service |

---

### TACTIC ACU-FT011: Maximum Unit Circumvention Through Multiple Claims
**Risk Level:** 🟡 MEDIUM RISK

**1. Description:**  
Provider submits multiple claims for same date of service to exceed MFD limits, using different claim numbers or submission times.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|
| 97810, 97813, S8930 | Inline |

**3. Modifiers Misused:**  
None

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Submit separate claims for same DOS hoping system won't aggregate units across claims for same patient/date.

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F11A | 97810 | Initial acupuncture | First claim |
| CLM-F11B | 97810 | Additional initial acupuncture | Exceed MFD limit |

---

### TACTIC ACU-FT012: Facility vs Professional Split Billing
**Risk Level:** 🟡 MEDIUM RISK

**1. Description:**  
Provider bills acupuncture services under both facility and professional components to double bill for same service.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|
| 97810, 97811, 97813, 97814 | Inline |

**3. Modifiers Misused:**  
26, TC

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Use professional and technical component modifiers inappropriately or bill same service under different provider types.

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F12 | 97810 | Facility acupuncture | Double billing |
| CLM-F12 | 97810 | Professional component | Same service |

---

### TACTIC ACU-FT016: Modifier Stacking for Unbundling
**Risk Level:** 🟡 MEDIUM RISK

**1. Description:**  
Provider uses multiple inappropriate modifiers simultaneously to justify billing bundled services separately.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|
| A4212, A4215, 97014, 97032 | Inline |

**3. Modifiers Misused:**  
59, XE, XP, XS, XU

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Apply multiple unbundling modifiers to same claim line hoping one will bypass edit controls.

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F16 | A4212 | Distinct separate service | Unbundle included supply |

---

### TACTIC ACU-FT018: Location Code Manipulation
**Risk Level:** 🟡 MEDIUM RISK

**1. Description:**  
Provider changes place of service codes to justify different billing rules or avoid certain edits.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|
| 97810, 97811, 97813, 97814 | Inline |

**3. Modifiers Misused:**  
None

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Use different POS codes to make services appear as separate encounters or to access different reimbursement rates.

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F18 | 97810 | Office visit | Manipulate billing rules |
| CLM-F18 | 97813 | Home visit | Same location |

---

### TACTIC ACU-FT019: Diagnosis Code Manipulation
**Risk Level:** 🟡 MEDIUM RISK

**1. Description:**  
Provider uses inappropriate or inflated diagnosis codes to justify medical necessity for higher unit counts or frequency.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|
| S8930 | Inline |

**3. Modifiers Misused:**  
None

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Use more severe diagnosis codes than supported by documentation to justify maximum unit billing.

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F19 | S8930 | Maximum units for severe condition | Mild condition documented |


---

## Summary Tables

### Denial Rules Summary (Sorted by Severity)
| Severity | Rule ID | Denial Code | Description | Key Condition |
|----------|---------|-------------|-------------|---------------|
| 🔴 CRITICAL | ACU-001 | ACU-MULT-INIT | Multiple Initial Acupuncture Codes ... | SAME_DAY |
| 🔴 CRITICAL | ACU-002 | ACU-MAX-UNITS-97810 | Maximum Units Per Day Exceeded - 97... | SAME_DAY |
| 🔴 CRITICAL | ACU-003 | ACU-MAX-UNITS-97811 | Maximum Units Per Day Exceeded - 97... | SAME_DAY |
| 🔴 CRITICAL | ACU-004 | ACU-MAX-UNITS-97813 | Maximum Units Per Day Exceeded - 97... | SAME_DAY |
| 🔴 CRITICAL | ACU-005 | ACU-MAX-UNITS-97814 | Maximum Units Per Day Exceeded - 97... | SAME_DAY |
| 🔴 CRITICAL | ACU-006 | ACU-MAX-UNITS-S8930 | Maximum Units Per Day Exceeded - S8... | SAME_DAY |
| 🔴 CRITICAL | ACU-007 | ACU-NEEDLE-BUNDLED | Bundled Needle Supplies with Acupun... | SAME_DAY |
| 🔴 CRITICAL | ACU-008 | ACU-ELEC-STIM-BUNDLED-97014 | Electrical Stimulation with Electri... | SAME_DAY |
| 🔴 CRITICAL | ACU-009 | ACU-ELEC-STIM-BUNDLED-97032 | Electrical Stimulation with Electri... | SAME_DAY |
| 🔴 CRITICAL | ACU-010 | ACU-G0283-BUNDLED | G0283 Bundled with Electrical Acupu... | SAME_DAY |
| 🟡 MEDIUM | ACU-012 | ACU-TIME-INVALID | Time-Based Billing Without Face-to-... | DOCUMENTATION_REVIEW |
| 🟡 MEDIUM | ACU-013 | ACU-PROVIDER-TYPE | Non-Qualified Provider Type | PROVIDER_TYPE_RESTRICTION |
| 🟢 LOW | ACU-011 | ACU-EM-NOT-SEPARATE | E/M Service Without Significant Sep... | SAME_DAY |
| 🟢 LOW | ACU-014 | ACU-INSUFFICIENT-DOC | Insufficient Documentation for Serv... | DOCUMENTATION_REVIEW |
| 🟢 LOW | ACU-015 | ACU-INVALID-COMBO | Invalid Code Combination - Initial ... | SAME_DAY |

### Fraud Tactics Summary (Sorted by Risk)
| Risk | Tactic ID | Tactic Name |
|------|-----------|-------------|
| 🔴 HIGH | ACU-FT001 | Multiple Initial Code Billing Across Provider... |
| 🔴 HIGH | ACU-FT002 | Unit Inflation Through Time Manipulation |
| 🔴 HIGH | ACU-FT004 | Electrical Stimulation Unbundling |
| 🔴 HIGH | ACU-FT005 | E/M Service Upcoding Without Separate Service |
| 🔴 HIGH | ACU-FT007 | Phantom Face-to-Face Time Documentation |
| 🔴 HIGH | ACU-FT009 | Credential Misrepresentation |
| 🔴 HIGH | ACU-FT013 | Phantom Patient Services |
| 🔴 HIGH | ACU-FT014 | Upcoding Service Complexity |
| 🔴 HIGH | ACU-FT015 | Backdating Services |
| 🔴 HIGH | ACU-FT017 | Cross-Provider Coordination Fraud |
| 🔴 HIGH | ACU-FT020 | Rendering Provider Switching |
| 🟡 MEDIUM | ACU-FT003 | Needle Supply Unbundling |
| 🟡 MEDIUM | ACU-FT006 | Split Billing Across Dates |
| 🟡 MEDIUM | ACU-FT008 | Add-on Code Billing Without Initial |
| 🟡 MEDIUM | ACU-FT010 | G0283 Double Billing |
| 🟡 MEDIUM | ACU-FT011 | Maximum Unit Circumvention Through Multiple C... |
| 🟡 MEDIUM | ACU-FT012 | Facility vs Professional Split Billing |
| 🟡 MEDIUM | ACU-FT016 | Modifier Stacking for Unbundling |
| 🟡 MEDIUM | ACU-FT018 | Location Code Manipulation |
| 🟡 MEDIUM | ACU-FT019 | Diagnosis Code Manipulation |

---

## Attachments


---

*Generated by Pattern Discovery Agent on 2026-01-30 13:25:46*