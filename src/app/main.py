from pathlib import Path
    import json
    from fastapi import FastAPI
    from fastapi.responses import FileResponse, JSONResponse
    from fastapi.staticfiles import StaticFiles

    BASE = Path(__file__).resolve().parent
    WEB = BASE / 'web'
    DATA = {
  "cases": [
    {
      "case_id": "UW-2048",
      "applicant": "North Coast Cold Storage",
      "decision": "Refer with conditions",
      "confidence": 0.89
    },
    {
      "case_id": "UW-2052",
      "applicant": "Summit Fabrication Group",
      "decision": "Accept with exclusion",
      "confidence": 0.93
    },
    {
      "case_id": "UW-2057",
      "applicant": "Harbor Event Holdings",
      "decision": "Hold for inspection",
      "confidence": 0.81
    }
  ],
  "evidence": [
    {
      "source": "Safety audit PDF",
      "impact": "High",
      "note": "Refrigerant maintenance overdue in two facilities."
    },
    {
      "source": "Loss run image scan",
      "impact": "Medium",
      "note": "Slip-and-fall frequency improved year over year."
    },
    {
      "source": "Broker email thread",
      "impact": "High",
      "note": "Temporary staffing spike not reflected in original submission."
    }
  ]
}

    app = FastAPI(title='Underwriting Evidence Explorer', version='0.1.0')
    app.mount('/static', StaticFiles(directory=str(WEB)), name='static')

    @app.get('/')
    def root():
        return FileResponse(WEB / 'index.html')

    @app.get('/health')
    def health():
        return {'status': 'ok', 'project': 'underwriting-evidence-explorer'}

    @app.get('/api/overview')
    def overview():
        return JSONResponse(DATA)
