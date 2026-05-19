import os
from pathlib import Path
from urllib.parse import quote

from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse, Response
from fastapi.staticfiles import StaticFiles

load_dotenv(Path(__file__).parent / ".env")

from .generator import generate_report
from .models import PdfRequest, ReportInput, ReportResponse
from .pdf_maker import create_pdf

app = FastAPI(title="학원 월간 리포트 생성기")

FRONTEND_DIR = Path(__file__).parent.parent / "frontend"
app.mount("/static", StaticFiles(directory=str(FRONTEND_DIR)), name="static")


@app.get("/")
async def root():
    return FileResponse(str(FRONTEND_DIR / "index.html"))


@app.get("/result")
async def result_page():
    return FileResponse(str(FRONTEND_DIR / "result.html"))


@app.post("/generate-report", response_model=ReportResponse)
async def api_generate_report(data: ReportInput):
    api_key = os.environ.get("ANTHROPIC_API_KEY", "")
    if not api_key:
        raise HTTPException(
            status_code=500,
            detail="API 키가 설정되지 않았습니다. backend/.env 파일에 ANTHROPIC_API_KEY를 입력해주세요.",
        )

    try:
        report_text = await generate_report(data)
    except TimeoutError:
        raise HTTPException(
            status_code=504,
            detail="리포트 생성 시간이 초과되었습니다 (30초). 잠시 후 다시 시도해주세요.",
        )
    except Exception as e:
        err = str(e)
        if "401" in err or "authentication" in err.lower() or "invalid x-api-key" in err.lower():
            raise HTTPException(
                status_code=500,
                detail="API 키가 유효하지 않습니다. backend/.env 파일에 올바른 ANTHROPIC_API_KEY를 입력해주세요.",
            )
        raise HTTPException(status_code=500, detail=f"리포트 생성 중 오류가 발생했습니다: {err}")

    return ReportResponse(report_text=report_text)


@app.post("/generate-pdf")
async def api_generate_pdf(data: PdfRequest):
    try:
        pdf_bytes = create_pdf(data)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"PDF 생성 중 오류가 발생했습니다: {str(e)}")

    filename = f"{data.student_name}_{data.report_month}_리포트.pdf"
    encoded = quote(filename)
    return Response(
        content=pdf_bytes,
        media_type="application/pdf",
        headers={"Content-Disposition": f"attachment; filename*=UTF-8''{encoded}"},
    )
