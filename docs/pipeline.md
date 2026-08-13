# Treatment Full Pipeline — Technical Overview

## Pipeline Stages

### 1. Tooth Detection
- Identifies tooth numbers (1–32)
- Returns bounding boxes + confidence

### 2. Surface Segmentation
- Detects surfaces: O, M, D, B, L
- Returns surface + confidence

### 3. Condition Classification
- Caries
- Fracture
- Wear
- Missing tooth
- Restoration needed

### 4. CDT Mapping
Maps conditions to CDT codes:
- Caries → D2391–D2394
- Crown → D2750
- Wear → D9972
- Implant → D6010

### 5. Fee Calculation
Uses fee_schedule:
- fee = fee_schedule[code]

### 6. Insurance Calculation
Uses insurance_plan:
- insurance_pay = fee * (coverage / 100)
- patient_pay = fee - insurance_pay

### 7. Priority Scoring
Based on:
- severity
- surface confidence
- condition urgency

### 8. Category Grouping
Categories:
- Restorative
- Crown
- Implant
- Preventive
- Other

### 9. Narrative Generation
Creates dentist-style summary:
- Tooth-by-tooth
- Condition
- Recommended treatment

### 10. PMS Export
Generates payloads for:
- OpenDental
- Dentrix
- Eaglesoft
- Curve
- tab32
- Oryx
- CareStack
- Ascend
- Universal

## Output Structure
Returned as TreatmentPlanResponse:
- pipeline
- pms_export
