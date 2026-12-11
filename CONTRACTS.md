# LabSense Shared Contracts

## 1. Parsed Lab JSON Schema (Catherine -> Daniel & Gautham)
{
  "report_id": "string (uuid)",
  "user_id": "string (uuid)",
  "report_date": "YYYY-MM-DD",
  "biomarkers": [
    {
      "raw_name": "Hgb",
      "standard_name": "Hemoglobin",
      "loinc_code": "718-7",
      "value": 11.2,
      "unit": "g/dL",
      "ref_low": 13.5,
      "ref_high": 17.5,
      "flag": "LOW"
    }
  ]
}

## 2. Internal Python Module Interfaces (For Gautham's Agent)
- OCR (Catherine): `parse_lab_report(file_path: str) -> dict`
- Database (Daniel):
  - `save_report(parsed_data: dict) -> str`
  - `get_patient_labs(user_id: str, report_id: str | None = None) -> list[dict]`
  - `get_lab_trends(user_id: str, loinc_code: str) -> list[dict]`
- Vector RAG (Gagana): `search_medical_kb(query: str, loinc_code: str | None = None, top_k: int = 3) -> list[dict]`
- Safety (Asvin): `validate_response(draft: str, lab_data: list[dict]) -> dict`

## 3. REST Endpoints (For Mariya's Frontend)
- `POST /api/reports/upload` -> multipart `file` + `user_id`
- `GET /api/reports/{user_id}` -> returns list of parsed reports
- `POST /api/chat` -> `{ "user_id": "...", "report_id": "...", "message": "...", "session_id": "..." }`