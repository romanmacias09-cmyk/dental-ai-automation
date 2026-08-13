# Dental Automation API — Treatment Pipeline

## Endpoint
POST /treatment/analyze

## Description
Runs the full AI treatment pipeline:
- Tooth detection
- Surface segmentation
- CDT mapping
- Fee + insurance calculation
- Priority scoring
- Category grouping
- Narrative generation
- PMS export payloads

## Request
Content-Type: multipart/form-data

Fields:
- image: file (jpg, jpeg, png)
- software: string (optional, default: "Universal")

Example:
curl -X POST "http://localhost:8000/treatment/analyze" \
  -F "image=@tooth.jpg" \
  -F "software=Universal"

## Response (TreatmentPlanResponse)

{
  "pipeline": {
    "analysis": {...},
    "plan": {
      "procedures": [...],
      "category_summary": {...},
      "priority_summary": {...},
      "narrative": "Dentist-style summary...",
      "software_payload": {...}
    }
  },
  "pms_export": {
    "OpenDental": {...},
    "Dentrix": {...},
    "Eaglesoft": {...},
    "Curve": {...},
    "tab32": {...},
    "Oryx": {...},
    "CareStack": {...},
    "Ascend": {...},
    "Universal": {...}
  }
}
