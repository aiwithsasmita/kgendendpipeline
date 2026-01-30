# Add-on Codes Policy - Denial Rules & Fraud Tactics

**Policy Number:** 2026R0071A  
**Generated:** 2026-01-30 13:29  

---

## Policy Summary

UnitedHealthcare Add-on Codes Policy defining when add-on codes can be reimbursed only when reported with appropriate primary procedures by the same provider on same date of service, with specific exceptions for Mohs surgery, psychological testing, and critical care services.

---

## Code Reference Tables

### Inline Codes (from policy text)
| Code | Type |
|------|------|
| 13100 | CPT |
| 13101 | CPT |
| 13102 | CPT |
| 17311 | CPT |
| 17312 | CPT |
| 17313 | CPT |
| 17314 | CPT |
| 17315 | CPT |
| 96116 | CPT |
| 96121 | CPT |
| 96136 | CPT |
| 96137 | CPT |
| 96138 | CPT |
| 96139 | CPT |
| 99291 | CPT |
| 99292 | CPT |


---

## DENIAL RULES

### CRITICAL SEVERITY - Must Implement
*These rules are explicitly stated as denial triggers in the policy text.*

---

### RULE AOC-001: Add-on Code Without Primary Procedure
**Severity:** 🔴 CRITICAL

**1. Denial Code Description:**  
`AOC-STANDALONE` - Add-on codes reported as stand-alone codes without appropriate primary service/procedure are not reimbursable per CPT and CMS guidelines.

**2. CPT/HCPCS Codes Required:**
| Codes | Source |
|-------|--------|

**3. Modifiers:**  
No modifiers override this edit. Add-on codes must have corresponding primary codes.

**4. Other Codes/ICD:**  
N/A

**5. Denial Conditions:**
- MISSING_PRIMARY_CODE
- SAME_PROVIDER
- SAME_DATE

**6. Detection Logic:**  
For each add-on code (+symbol or ZZZ global days), verify corresponding primary code exists from same provider (TIN) on same date of service. If primary code missing, deny add-on code.

**7. Simulated Claims:**

| Claim | DOS | Code | Result |
|-------|-----|------|--------|
| CLM-001 | 2025-01-15 | 99292 | **DENIED: AOC-STANDALONE - Missing primary code 99291** |
| CLM-002 | 2025-01-15 | 99291 | **PAID** |
| CLM-003 | 2025-01-15 | 99292 | **PAID - Has primary 99291** |

---

### RULE AOC-002: Different Provider Add-on Code
**Severity:** 🔴 CRITICAL

**1. Denial Code Description:**  
`AOC-DIFF-PROV` - Add-on codes must be performed by the Same Individual Physician or Other Qualified Health Care Professional reporting the same Federal Tax Identification Number as the primary procedure.

**2. CPT/HCPCS Codes Required:**
| Codes | Source |
|-------|--------|

**3. Modifiers:**  
No modifiers allow different provider billing of add-on codes.

**4. Other Codes/ICD:**  
N/A

**5. Denial Conditions:**
- DIFFERENT_TIN
- SAME_DATE
- ADD_ON_CODE

**6. Detection Logic:**  
Compare TIN of add-on code claim with TIN of primary code claim. If TINs differ, deny add-on code.

**7. Simulated Claims:**

| Claim | DOS | Code | Result |
|-------|-----|------|--------|
| CLM-001 | 2025-01-15 | 99291 | **PAID** |
| CLM-002 | 2025-01-15 | 99292 | **DENIED: AOC-DIFF-PROV - Different TIN from primary** |

---

### RULE AOC-003: Different Date Add-on Code (General)
**Severity:** 🔴 CRITICAL

**1. Denial Code Description:**  
`AOC-DIFF-DATE` - Unless otherwise specified, add-on procedures must be reported with the primary procedure for the same date of service.

**2. CPT/HCPCS Codes Required:**
| Codes | Source |
|-------|--------|

**3. Modifiers:**  
No modifiers allow different date billing except for specific exceptions (Mohs, Psych testing).

**4. Other Codes/ICD:**  
N/A

**5. Denial Conditions:**
- DIFFERENT_DATE
- SAME_PROVIDER
- GENERAL_ADD_ON

**6. Detection Logic:**  
For general add-on codes (excluding Mohs 17312/17314/17315 and Psych 96121/96137/96139), verify same date of service as primary code. If dates differ, deny add-on code.

**7. Simulated Claims:**

| Claim | DOS | Code | Result |
|-------|-----|------|--------|
| CLM-001 | 2025-01-15 | 13101 | **PAID** |
| CLM-002 | 2025-01-16 | 13102 | **DENIED: AOC-DIFF-DATE - Different date from primary 13101** |

---

### RULE AOC-004: Incorrect Primary Code for Add-on
**Severity:** 🔴 CRITICAL

**1. Denial Code Description:**  
`AOC-WRONG-PRIMARY` - Add-on codes must be reported with their specific designated primary codes as defined by CPT guidelines and definitive sources.

**2. CPT/HCPCS Codes Required:**
| Codes | Source |
|-------|--------|
| 13102, 13101 | Inline (policy text) |

**3. Modifiers:**  
No modifiers override primary code requirements.

**4. Other Codes/ICD:**  
N/A

**5. Denial Conditions:**
- WRONG_PRIMARY_CODE
- SAME_PROVIDER
- SAME_DATE

**6. Detection Logic:**  
Verify add-on code is paired with correct primary code per CPT guidelines. Example: 13102 only valid with 13101, not with 13100.

**7. Simulated Claims:**

| Claim | DOS | Code | Result |
|-------|-----|------|--------|
| CLM-001 | 2025-01-15 | 13100 | **PAID** |
| CLM-002 | 2025-01-15 | 13102 | **DENIED: AOC-WRONG-PRIMARY - 13102 requires primary code 13101, not 13100** |

---

### RULE AOC-005: Critical Care Insufficient Time
**Severity:** 🔴 CRITICAL

**1. Denial Code Description:**  
`AOC-CC-TIME` - Critical care add-on code 99292 requires more than 74 minutes total time (104+ minutes for first add-on unit).

**2. CPT/HCPCS Codes Required:**
| Codes | Source |
|-------|--------|
| 99291, 99292 | Inline (policy text) |

**3. Modifiers:**  
No modifiers override time requirements.

**4. Other Codes/ICD:**  
N/A

**5. Denial Conditions:**
- INSUFFICIENT_TIME
- CRITICAL_CARE
- SAME_PROVIDER

**6. Detection Logic:**  
For 99292, verify total critical care time exceeds 74 minutes (99291 = 30-74 min, +99292 = each additional 30 min). Deny if less than 104 cumulative minutes documented.

**7. Simulated Claims:**

| Claim | DOS | Code | Result |
|-------|-----|------|--------|
| CLM-001 | 2025-01-15 | 99291 | **PAID** |
| CLM-002 | 2025-01-15 | 99292 | **DENIED: AOC-CC-TIME - Insufficient time for add-on (need 104+ min total)** |

---

### RULE AOC-006: Mohs Surgery Wrong Claim Submission
**Severity:** 🔴 CRITICAL

**1. Denial Code Description:**  
`AOC-MOHS-CLAIM` - Mohs add-on codes (17312, 17314, 17315) should be reported on same claim as primary Mohs procedure even when dates of service differ.

**2. CPT/HCPCS Codes Required:**
| Codes | Source |
|-------|--------|
| 17311, 17312, 17313, 17314, 17315 | Inline (policy text) |

**3. Modifiers:**  
No specific modifier requirements but same claim submission recommended.

**4. Other Codes/ICD:**  
N/A

**5. Denial Conditions:**
- SEPARATE_CLAIM
- MOHS_ADD_ON
- DIFFERENT_DATE

**6. Detection Logic:**  
For Mohs add-on codes on different dates, verify they are linked to primary Mohs procedure. While not required to be same claim, recommend denial if no linkage established.

**7. Simulated Claims:**

| Claim | DOS | Code | Result |
|-------|-----|------|--------|
| CLM-001 | 2025-01-15 | 17311 | **PAID** |
| CLM-002 | 2025-01-16 | 17312 | **PAID - Mohs exception allows different date** |

---

### RULE AOC-008: Add-on Code Exceeds Maximum Units
**Severity:** 🔴 CRITICAL

**1. Denial Code Description:**  
`AOC-MAX-UNITS` - Add-on codes billed with excessive units without corresponding primary procedure units or clinical justification.

**2. CPT/HCPCS Codes Required:**
| Codes | Source |
|-------|--------|

**3. Modifiers:**  
No modifiers override unit limitations.

**4. Other Codes/ICD:**  
N/A

**5. Denial Conditions:**
- EXCESSIVE_UNITS
- ADD_ON_CODE
- INSUFFICIENT_PRIMARY

**6. Detection Logic:**  
Compare units of add-on code to units of primary code. Deny excessive add-on units that exceed reasonable ratio to primary procedure.

**7. Simulated Claims:**

| Claim | DOS | Code | Result |
|-------|-----|------|--------|
| CLM-001 | 2025-01-15 | 13101 | **PAID** |
| CLM-002 | 2025-01-15 | 13102 | **DENIED: AOC-MAX-UNITS - Excessive add-on units vs primary** |

---

### RULE AOC-009: Critical Care Same Specialty Multiple Providers Invalid
**Severity:** 🔴 CRITICAL

**1. Denial Code Description:**  
`AOC-CC-SPECIALTY` - Critical care add-on codes by same specialty providers must meet specific criteria for separate reimbursement.

**2. CPT/HCPCS Codes Required:**
| Codes | Source |
|-------|--------|
| 99291, 99292 | Inline (policy text) |

**3. Modifiers:**  
No modifiers override specialty restrictions.

**4. Other Codes/ICD:**  
N/A

**5. Denial Conditions:**
- SAME_SPECIALTY
- MULTIPLE_PROVIDERS
- INSUFFICIENT_JUSTIFICATION

**6. Detection Logic:**  
For 99292 by same specialty different providers, verify each provider's individual contribution meets minimum time requirements and clinical necessity.

**7. Simulated Claims:**

| Claim | DOS | Code | Result |
|-------|-----|------|--------|
| CLM-001 | 2025-01-15 | 99291 | **PAID** |
| CLM-002 | 2025-01-15 | 99292 | **REVIEW REQUIRED - Same specialty critical care** |

---

### RULE AOC-010: Add-on Code Without Qualifying Circumstances
**Severity:** 🔴 CRITICAL

**1. Denial Code Description:**  
`AOC-NO-QUALIFY` - Add-on codes that require specific qualifying circumstances or conditions not met.

**2. CPT/HCPCS Codes Required:**
| Codes | Source |
|-------|--------|

**3. Modifiers:**  
No modifiers substitute for qualifying circumstances.

**4. Other Codes/ICD:**  
May require specific ICD-10 codes or documentation

**5. Denial Conditions:**
- MISSING_QUALIFIER
- ADD_ON_CODE
- INSUFFICIENT_DOCUMENTATION

**6. Detection Logic:**  
Verify add-on codes that require specific circumstances (complexity, additional time, etc.) have supporting documentation or qualifying conditions.

**7. Simulated Claims:**

| Claim | DOS | Code | Result |
|-------|-----|------|--------|
| CLM-001 | 2025-01-15 | PRIMARY | **PAID** |
| CLM-002 | 2025-01-15 | ADD-ON | **DENIED: AOC-NO-QUALIFY - Missing qualifying circumstances** |

---

### LOW SEVERITY - Nice to Have
*These rules are inferred or provide additional validation.*

---

### RULE AOC-007: Psychological Testing Wrong Claim Submission
**Severity:** 🟢 LOW

**1. Denial Code Description:**  
`AOC-PSYCH-CLAIM` - Psychological testing add-on codes (96121, 96137, 96139) may be performed on different dates but must link to primary testing codes.

**2. CPT/HCPCS Codes Required:**
| Codes | Source |
|-------|--------|
| 96116, 96121, 96136, 96137, 96138, 96139 | Inline (policy text) |

**3. Modifiers:**  
No specific modifier requirements.

**4. Other Codes/ICD:**  
N/A

**5. Denial Conditions:**
- MISSING_PRIMARY_PSYCH
- PSYCH_ADD_ON
- NO_LINKAGE

**6. Detection Logic:**  
For psychological testing add-on codes, verify corresponding primary testing code exists within reasonable timeframe even if different date.

**7. Simulated Claims:**

| Claim | DOS | Code | Result |
|-------|-----|------|--------|
| CLM-001 | 2025-01-15 | 96116 | **PAID** |
| CLM-002 | 2025-01-16 | 96121 | **PAID - Psych testing exception allows different date** |

---

### RULE AOC-011: Add-on Code Duplicate Billing Same Service
**Severity:** 🟢 LOW

**1. Denial Code Description:**  
`AOC-DUPLICATE` - Multiple add-on codes billed for the same additional service or when primary code already includes the add-on service.

**2. CPT/HCPCS Codes Required:**
| Codes | Source |
|-------|--------|

**3. Modifiers:**  
Modifier 59/XE/XP/XS/XU do not override when service is truly duplicate.

**4. Other Codes/ICD:**  
N/A

**5. Denial Conditions:**
- DUPLICATE_SERVICE
- SAME_PROVIDER
- SAME_DATE

**6. Detection Logic:**  
Identify when multiple add-on codes describe the same additional work or when primary procedure already includes the add-on service component.

**7. Simulated Claims:**

| Claim | DOS | Code | Result |
|-------|-----|------|--------|
| CLM-001 | 2025-01-15 | PRIMARY | **PAID** |
| CLM-002 | 2025-01-15 | ADD-ON-1 | **PAID** |
| CLM-003 | 2025-01-15 | ADD-ON-2 | **DENIED: AOC-DUPLICATE - Same service as ADD-ON-1** |

---

### RULE AOC-012: Add-on Code Billed as Primary
**Severity:** 🟢 LOW

**1. Denial Code Description:**  
`AOC-PRIMARY-BILL` - Add-on codes incorrectly billed as primary procedures without appropriate add-on designation.

**2. CPT/HCPCS Codes Required:**
| Codes | Source |
|-------|--------|

**3. Modifiers:**  
No modifiers convert add-on codes to primary codes.

**4. Other Codes/ICD:**  
N/A

**5. Denial Conditions:**
- ADD_ON_AS_PRIMARY
- MISSING_TRUE_PRIMARY
- INCORRECT_BILLING

**6. Detection Logic:**  
Identify add-on codes (+ symbol, ZZZ global days) billed without corresponding primary codes or billed in primary position inappropriately.

**7. Simulated Claims:**

| Claim | DOS | Code | Result |
|-------|-----|------|--------|
| CLM-001 | 2025-01-15 | 99292 | **DENIED: AOC-PRIMARY-BILL - Add-on code cannot be primary** |


---

## FRAUD TACTICS / EXPLOITATION PATTERNS

### HIGH RISK - Priority Detection
*These tactics have significant financial impact and should be prioritized for detection.*

---

### TACTIC AOC-FT001: Stand-alone Add-on Code Billing
**Risk Level:** 🔴 HIGH RISK

**1. Description:**  
Provider bills add-on codes without corresponding primary procedures to maximize revenue, hoping automated systems won't catch the missing primary code.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|
| 99292, 13102 | Inline |

**3. Modifiers Misused:**  
59, XE

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Bill high-value add-on codes independently, use unbundling modifiers to suggest separate service, submit on different dates or separate claims to avoid detection.

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F1 | 99292 | Critical care add-on with modifier 59 | Bill add-on without primary 99291 |

---

### TACTIC AOC-FT002: Cross-Provider Add-on Billing
**Risk Level:** 🔴 HIGH RISK

**1. Description:**  
Provider has associate or different TIN bill add-on codes while primary procedure billed under different provider to circumvent same-provider requirement.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|

**3. Modifiers Misused:**  
AS, 80

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Split billing between multiple TINs or NPIs within same practice, use assistant surgeon modifiers to justify different provider, coordinate timing to appear legitimate.

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F1 | PRIMARY | Main procedure | N/A |
| CLM-F2 | ADD-ON | Assistant performed add-on | Circumvent same-provider rule |

---

### TACTIC AOC-FT004: Wrong Primary Code Pairing
**Risk Level:** 🔴 HIGH RISK

**1. Description:**  
Provider intentionally pairs add-on codes with incorrect but paid primary codes to ensure reimbursement when correct primary would be denied or not performed.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|
| 13102, 13100, 13101 | Inline |

**3. Modifiers Misused:**  
59, XE

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Bill add-on code 13102 with 13100 instead of required 13101, use modifiers to suggest distinct service, hope automated edits don't catch specific pairing requirements.

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F1 | 13100 | Repair procedure | N/A |
| CLM-F2 | 13102 | Additional repair with modifier | Wrong primary pairing to get add-on paid |

---

### TACTIC AOC-FT005: Critical Care Time Inflation
**Risk Level:** 🔴 HIGH RISK

**1. Description:**  
Provider inflates critical care time documentation to justify add-on code 99292 billing when actual time was insufficient.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|
| 99291, 99292 | Inline |

**3. Modifiers Misused:**  
N/A

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Document false time entries showing 104+ minutes when actual time was less, create phantom critical care activities, bill multiple 99292 units with inflated time documentation.

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F1 | 99291 | Critical care 74 minutes | N/A |
| CLM-F2 | 99292 | Additional 30 minutes | False time documentation - actual total was 60 minutes |

---

### TACTIC AOC-FT006: Excessive Add-on Unit Billing
**Risk Level:** 🔴 HIGH RISK

**1. Description:**  
Provider bills multiple units of add-on codes without corresponding multiple units of primary procedures or clinical justification.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|

**3. Modifiers Misused:**  
59, XE, XP

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Bill 5 units of add-on code with only 1 unit of primary, use multiple modifiers to suggest separate services, claim each unit represents different anatomical site or time period.

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F1 | PRIMARY | Single procedure | N/A |
| CLM-F2 | ADD-ON | Multiple additional services | Excessive units without justification |

---

### TACTIC AOC-FT009: Same Specialty Critical Care Coordination
**Risk Level:** 🔴 HIGH RISK

**1. Description:**  
Multiple providers of same specialty coordinate to bill critical care add-on codes without meeting individual contribution requirements.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|
| 99291, 99292 | Inline |

**3. Modifiers Misused:**  
N/A

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Coordinate between same-specialty providers to each bill critical care codes, fabricate individual time contributions, share patient care documentation to support multiple billings.

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F1 | 99291 | Cardiologist A critical care | N/A |
| CLM-F2 | 99292 | Cardiologist B additional care | Coordinated billing without individual contributions |

---

### TACTIC AOC-FT011: Phantom Primary Procedure Creation
**Risk Level:** 🔴 HIGH RISK

**1. Description:**  
Provider creates false documentation of primary procedures to justify billing of profitable add-on codes that were actually performed standalone.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|

**3. Modifiers Misused:**  
N/A

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Document phantom primary procedures in medical records, bill low-value primary codes that won't be scrutinized, focus revenue on high-value add-on codes that require the phantom primary.

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F1 | LOW-VALUE-PRIMARY | Documented primary procedure | Phantom procedure to justify add-on |
| CLM-F2 | HIGH-VALUE-ADD-ON | Legitimate add-on to primary | Real service billed as add-on |

---

### TACTIC AOC-FT013: Add-on Code Primary Position Fraud
**Risk Level:** 🔴 HIGH RISK

**1. Description:**  
Provider bills add-on codes in primary position with higher reimbursement rates, avoiding add-on code detection systems.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|

**3. Modifiers Misused:**  
53

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Bill add-on codes as primary procedures on separate claims, use discontinued procedure modifiers to explain why 'primary' procedure has add-on characteristics, submit to different payers to avoid cross-referencing.

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F1 | ADD-ON-CODE | Primary procedure discontinued | Bill add-on as primary for higher rate |

---

### TACTIC AOC-FT014: Qualifying Circumstances Fabrication
**Risk Level:** 🔴 HIGH RISK

**1. Description:**  
Provider fabricates qualifying circumstances or conditions required for add-on code billing when circumstances don't actually exist.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|

**3. Modifiers Misused:**  
22, QX, QY

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Create false documentation of complexity, additional time, or special circumstances, use qualifying circumstance modifiers inappropriately, fabricate patient conditions that justify add-on codes.

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F1 | PRIMARY | Base procedure | N/A |
| CLM-F2 | ADD-ON | Unusual complexity documented | Fabricated complexity to justify add-on |

---

### TACTIC AOC-FT017: Cross-Specialty Critical Care Abuse
**Risk Level:** 🔴 HIGH RISK

**1. Description:**  
Different specialty providers coordinate to bill critical care codes claiming each provided distinct specialty-specific critical care when actual care was routine.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|
| 99291, 99292 | Inline |

**3. Modifiers Misused:**  
N/A

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Coordinate between different specialties to each bill critical care, claim each specialty provided unique critical care expertise, fabricate specialty-specific interventions to justify separate billing.

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F1 | 99291 | Cardiac critical care | N/A |
| CLM-F2 | 99292 | Pulmonary critical care | Routine care billed as specialty critical care |

---

### TACTIC AOC-FT018: Add-on Code Bundling Reversal
**Risk Level:** 🔴 HIGH RISK

**1. Description:**  
Provider unbundles services that should be included in primary procedure and bills them as separate add-on codes using inappropriate modifiers.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|

**3. Modifiers Misused:**  
59, XE, XP, XS, XU

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Identify components of primary procedures that are typically bundled, bill these components as separate add-on codes, use all available unbundling modifiers to bypass edits.

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F1 | PRIMARY | Main procedure | N/A |
| CLM-F2 | BUNDLED-COMPONENT | Separate encounter add-on | Unbundle included component |

---

### TACTIC AOC-FT020: Add-on Code Documentation Laundering
**Risk Level:** 🔴 HIGH RISK

**1. Description:**  
Provider creates elaborate false documentation to support add-on code billing, including fabricated time logs, complexity assessments, and clinical justifications.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|

**3. Modifiers Misused:**  
22, QX, QY, QZ

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Create comprehensive false medical records supporting add-on codes, fabricate time documentation for time-based add-on codes, create phantom complexity to justify additional work add-on codes.

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F1 | PRIMARY | N/A | N/A |
| CLM-F2 | ADD-ON | N/A | Documentation fraud to support add-on billing |

---

### MEDIUM RISK - Standard Detection
*These tactics should be monitored as part of routine fraud detection.*

---

### TACTIC AOC-FT003: Date Manipulation for Add-on Codes
**Risk Level:** 🟡 MEDIUM RISK

**1. Description:**  
Provider manipulates dates of service to bill add-on codes separately or to avoid detection of missing primary procedures.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|

**3. Modifiers Misused:**  
76, 77

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Bill add-on codes on different dates claiming repeat procedures, backdate or forward-date services, use Mohs/psych testing exceptions inappropriately for other add-on codes.

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F1 | PRIMARY | Initial procedure | N/A |
| CLM-F2 | ADD-ON | Repeat procedure next day | Avoid same-day add-on detection |

---

### TACTIC AOC-FT007: Mohs Exception Abuse
**Risk Level:** 🟡 MEDIUM RISK

**1. Description:**  
Provider uses Mohs surgery different-date exception to bill other add-on codes on different dates claiming similar multi-day procedures.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|
| 17311, 17312, 17313, 17314, 17315 | Inline |

**3. Modifiers Misused:**  
58, 78

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Bill non-Mohs add-on codes on different dates using staged procedure modifiers, claim procedures extended beyond initial date like Mohs, misrepresent other procedures as multi-stage.

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F1 | NON-MOHS-PRIMARY | Initial procedure | N/A |
| CLM-F2 | NON-MOHS-ADD-ON | Staged procedure like Mohs | Abuse Mohs exception for other codes |

---

### TACTIC AOC-FT008: Psychological Testing Exception Abuse
**Risk Level:** 🟡 MEDIUM RISK

**1. Description:**  
Provider uses psychological testing different-date exception to bill other add-on codes claiming extended testing periods.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|
| 96116, 96121, 96136, 96137, 96138, 96139 | Inline |

**3. Modifiers Misused:**  
76, 77

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Bill non-psychological add-on codes on different dates claiming extended evaluation periods, misrepresent other services as requiring multiple sessions like psychological testing.

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F1 | NON-PSYCH-PRIMARY | Initial evaluation | N/A |
| CLM-F2 | NON-PSYCH-ADD-ON | Extended evaluation like psych testing | Abuse psych testing exception |

---

### TACTIC AOC-FT010: Add-on Code Upcoding
**Risk Level:** 🟡 MEDIUM RISK

**1. Description:**  
Provider bills higher-value add-on codes instead of appropriate lower-value add-on codes or converts included services to add-on codes.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|

**3. Modifiers Misused:**  
22

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Bill complex add-on codes for simple additional work, use increased procedural services modifier to justify higher add-on codes, convert bundled services to separate add-on codes.

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F1 | PRIMARY | Base procedure | N/A |
| CLM-F2 | HIGH-VALUE-ADD-ON | Complex additional work | Should be lower-value add-on or included in primary |

---

### TACTIC AOC-FT012: Duplicate Add-on Service Billing
**Risk Level:** 🟡 MEDIUM RISK

**1. Description:**  
Provider bills multiple add-on codes that describe the same additional work or bills add-on codes for services already included in primary procedure.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|

**3. Modifiers Misused:**  
59, XE, XP, XS

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Bill multiple add-on codes for same additional work using different anatomical modifiers, bill add-on codes for work included in primary procedure, use unbundling modifiers to suggest distinct services.

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F1 | PRIMARY | Main procedure | N/A |
| CLM-F2 | ADD-ON-1 | Additional work | N/A |
| CLM-F3 | ADD-ON-2 | Distinct additional work | Same work as ADD-ON-1 |

---

### TACTIC AOC-FT015: Group Practice Add-on Splitting
**Risk Level:** 🟡 MEDIUM RISK

**1. Description:**  
Group practice splits add-on codes among different providers within same TIN to maximize reimbursement and avoid detection of excessive billing.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|

**3. Modifiers Misused:**  
AS, 80, 81, 82

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Distribute add-on codes among group providers, use assistant surgeon modifiers to justify multiple providers, coordinate documentation to support multiple individual contributions.

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F1 | PRIMARY | Main surgeon | N/A |
| CLM-F2 | ADD-ON | Assistant performed add-on | Split billing within group |

---

### TACTIC AOC-FT016: Retroactive Add-on Code Addition
**Risk Level:** 🟡 MEDIUM RISK

**1. Description:**  
Provider submits corrected claims adding add-on codes to previously paid primary procedures, claiming the add-on work was performed but initially forgotten.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|

**3. Modifiers Misused:**  
N/A

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Submit original claims with only primary codes, after payment received submit corrected claims adding add-on codes, claim additional work was performed but not initially billed.

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-ORIG | PRIMARY | Original procedure | N/A |
| CLM-CORR | ADD-ON | Corrected claim - add-on work was performed | Retroactive addition of phantom add-on work |

---

### TACTIC AOC-FT019: Add-on Code Claim Splitting
**Risk Level:** 🟡 MEDIUM RISK

**1. Description:**  
Provider splits add-on codes and primary codes across multiple claims, different dates, or different billing entities to avoid automated edits.

**2. CPT Codes Exploited:**
| Codes | Source |
|-------|--------|

**3. Modifiers Misused:**  
76, 77, 78, 79

**4. Other Codes:**  
N/A

**5. Exploitation Logic:**  
Submit primary code on one claim and add-on codes on separate claims, use repeat procedure modifiers to justify separate submissions, coordinate timing to avoid same-day detection.

**6. Example Fraud Claim:**

| Claim | Code | Justification | Actual Intent |
|-------|------|---------------|---------------|
| CLM-F1 | PRIMARY | Initial procedure | N/A |
| CLM-F2 | ADD-ON | Repeat procedure same day | Split to avoid add-on detection |


---

## Summary Tables

### Denial Rules Summary (Sorted by Severity)
| Severity | Rule ID | Denial Code | Description | Key Condition |
|----------|---------|-------------|-------------|---------------|
| 🔴 CRITICAL | AOC-001 | AOC-STANDALONE | Add-on Code Without Primary Procedu... | MISSING_PRIMARY_CODE |
| 🔴 CRITICAL | AOC-002 | AOC-DIFF-PROV | Different Provider Add-on Code | DIFFERENT_TIN |
| 🔴 CRITICAL | AOC-003 | AOC-DIFF-DATE | Different Date Add-on Code (General... | DIFFERENT_DATE |
| 🔴 CRITICAL | AOC-004 | AOC-WRONG-PRIMARY | Incorrect Primary Code for Add-on | WRONG_PRIMARY_CODE |
| 🔴 CRITICAL | AOC-005 | AOC-CC-TIME | Critical Care Insufficient Time | INSUFFICIENT_TIME |
| 🔴 CRITICAL | AOC-006 | AOC-MOHS-CLAIM | Mohs Surgery Wrong Claim Submission | SEPARATE_CLAIM |
| 🔴 CRITICAL | AOC-008 | AOC-MAX-UNITS | Add-on Code Exceeds Maximum Units | EXCESSIVE_UNITS |
| 🔴 CRITICAL | AOC-009 | AOC-CC-SPECIALTY | Critical Care Same Specialty Multip... | SAME_SPECIALTY |
| 🔴 CRITICAL | AOC-010 | AOC-NO-QUALIFY | Add-on Code Without Qualifying Circ... | MISSING_QUALIFIER |
| 🟢 LOW | AOC-007 | AOC-PSYCH-CLAIM | Psychological Testing Wrong Claim S... | MISSING_PRIMARY_PSYCH |
| 🟢 LOW | AOC-011 | AOC-DUPLICATE | Add-on Code Duplicate Billing Same ... | DUPLICATE_SERVICE |
| 🟢 LOW | AOC-012 | AOC-PRIMARY-BILL | Add-on Code Billed as Primary | ADD_ON_AS_PRIMARY |

### Fraud Tactics Summary (Sorted by Risk)
| Risk | Tactic ID | Tactic Name |
|------|-----------|-------------|
| 🔴 HIGH | AOC-FT001 | Stand-alone Add-on Code Billing |
| 🔴 HIGH | AOC-FT002 | Cross-Provider Add-on Billing |
| 🔴 HIGH | AOC-FT004 | Wrong Primary Code Pairing |
| 🔴 HIGH | AOC-FT005 | Critical Care Time Inflation |
| 🔴 HIGH | AOC-FT006 | Excessive Add-on Unit Billing |
| 🔴 HIGH | AOC-FT009 | Same Specialty Critical Care Coordination |
| 🔴 HIGH | AOC-FT011 | Phantom Primary Procedure Creation |
| 🔴 HIGH | AOC-FT013 | Add-on Code Primary Position Fraud |
| 🔴 HIGH | AOC-FT014 | Qualifying Circumstances Fabrication |
| 🔴 HIGH | AOC-FT017 | Cross-Specialty Critical Care Abuse |
| 🔴 HIGH | AOC-FT018 | Add-on Code Bundling Reversal |
| 🔴 HIGH | AOC-FT020 | Add-on Code Documentation Laundering |
| 🟡 MEDIUM | AOC-FT003 | Date Manipulation for Add-on Codes |
| 🟡 MEDIUM | AOC-FT007 | Mohs Exception Abuse |
| 🟡 MEDIUM | AOC-FT008 | Psychological Testing Exception Abuse |
| 🟡 MEDIUM | AOC-FT010 | Add-on Code Upcoding |
| 🟡 MEDIUM | AOC-FT012 | Duplicate Add-on Service Billing |
| 🟡 MEDIUM | AOC-FT015 | Group Practice Add-on Splitting |
| 🟡 MEDIUM | AOC-FT016 | Retroactive Add-on Code Addition |
| 🟡 MEDIUM | AOC-FT019 | Add-on Code Claim Splitting |

---

## Attachments


---

*Generated by Pattern Discovery Agent on 2026-01-30 13:29:36*