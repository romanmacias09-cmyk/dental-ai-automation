from fastapi import FastAPI

# ------------------------------------------------------------
# API ROUTERS (now inside /routers)
# ------------------------------------------------------------
from routers.upload_api import router as upload_router
from routers.ocr_api import router as ocr_router
from routers.eob_api import router as eob_router

from routers.claim_api import router as claim_router
from routers.claim_export_api import router as claim_export_router
from routers.claim_status_api import router as claim_status_router

from routers.underpayment_api import router as underpayment_router
from routers.appeal_api import router as appeal_router

from routers.era_api import router as era_router
from routers.payment_posting_api import router as payment_posting_router

from routers.resubmission_api import router as resubmission_router
from routers.pdf_builder_api import router as pdf_builder_router
from routers.send_packet_api import router as send_packet_router
from routers.portal_upload_api import router as portal_upload_router
from routers.response_tracking_api import router as response_tracking_router
from routers.claim_analytics_api import router as claim_analytics_router
from routers.claim_prediction_api import router as claim_prediction_router
from routers.eligibility_api import router as eligibility_router

# NEW — Unified Treatment Pipeline
from routers.treatment_full_pipeline_api import router as full_pipeline_router

# ------------------------------------------------------------
# FASTAPI APP
# ------------------------------------------------------------
app = FastAPI(
    title="Dental Automation API",
    version="2.0.0",
    description="Unified dental automation backend including claims, EOB, ERA, OCR, treatment planning, and PMS export."
)

# ------------------------------------------------------------
# ROUTER INCLUDES
# ------------------------------------------------------------
# Upload / OCR / EOB
app.include_router(upload_router, prefix="/upload")
app.include_router(ocr_router, prefix="/ocr")
app.include_router(eob_router, prefix="/eob")

# Claims
app.include_router(claim_router, prefix="/claim")
app.include_router(claim_export_router, prefix="/claim")
app.include_router(claim_status_router, prefix="/claim")

# Underpayment / Appeals
app.include_router(underpayment_router, prefix="/claim")
app.include_router(appeal_router, prefix="/claim")

# ERA / Payment Posting
app.include_router(era_router, prefix="/claim")
app.include_router(payment_posting_router, prefix="/claim")

# Resubmission / PDF Builder / Packet Sending
app.include_router(resubmission_router, prefix="/claim")
app.include_router(pdf_builder_router, prefix="/claim")
app.include_router(send_packet_router, prefix="/claim")

# Portal Upload / Response Tracking
app.include_router(portal_upload_router, prefix="/claim")
app.include_router(response_tracking_router, prefix="/claim")

# Analytics / Prediction / Eligibility
app.include_router(claim_analytics_router, prefix="/claim")
app.include_router(claim_prediction_router, prefix="/claim")
app.include_router(eligibility_router, prefix="/claim")

# NEW — Unified Treatment Plan Pipeline
app.include_router(full_pipeline_router, prefix="/treatment")

# ------------------------------------------------------------
# ROOT ENDPOINT
# ------------------------------------------------------------
@app.get("/")
def root():
    return {
        "message": "Dental Automation API is running",
        "version": "2.0.0"
    }

