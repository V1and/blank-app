from weasyprint import HTML
from .models import PdfRequest


PDF_TEMPLATE = """<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="UTF-8">
<style>
  @import url('https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;500;700&display=swap');

  * {{ box-sizing: border-box; margin: 0; padding: 0; }}

  body {{
    font-family: 'Noto Sans KR', 'Malgun Gothic', sans-serif;
    font-size: 11pt;
    line-height: 1.8;
    color: #333;
    padding: 0;
  }}

  .page {{
    width: 210mm;
    min-height: 297mm;
    padding: 20mm 18mm;
    position: relative;
  }}

  /* 헤더 */
  .header {{
    display: flex;
    justify-content: space-between;
    align-items: flex-start;
    border-bottom: 3px solid #2c5f8a;
    padding-bottom: 14px;
    margin-bottom: 24px;
  }}

  .academy-name {{
    font-size: 20pt;
    font-weight: 700;
    color: #2c5f8a;
  }}

  .academy-sub {{
    font-size: 10pt;
    color: #888;
    margin-top: 4px;
  }}

  .header-right {{
    text-align: right;
    font-size: 10pt;
    color: #555;
  }}

  .report-title {{
    text-align: center;
    font-size: 16pt;
    font-weight: 700;
    color: #2c5f8a;
    margin-bottom: 20px;
    letter-spacing: 2px;
  }}

  /* 학생 정보 테이블 */
  .info-table {{
    width: 100%;
    border-collapse: collapse;
    margin-bottom: 28px;
    font-size: 10.5pt;
  }}

  .info-table td {{
    padding: 8px 12px;
    border: 1px solid #d0d8e4;
  }}

  .info-table .label {{
    background-color: #eaf0f8;
    font-weight: 700;
    color: #2c5f8a;
    width: 22%;
    text-align: center;
  }}

  .info-table .value {{
    background-color: #fff;
    width: 28%;
  }}

  /* 리포트 본문 */
  .report-section-title {{
    font-size: 11pt;
    font-weight: 700;
    color: #2c5f8a;
    border-left: 4px solid #2c5f8a;
    padding-left: 10px;
    margin-bottom: 12px;
  }}

  .report-body {{
    background-color: #fafbfd;
    border: 1px solid #d0d8e4;
    border-radius: 4px;
    padding: 18px 20px;
    font-size: 11pt;
    line-height: 2;
    white-space: pre-wrap;
    word-break: keep-all;
    margin-bottom: 36px;
  }}

  /* 서명란 */
  .signature-section {{
    margin-top: auto;
    border-top: 1px solid #d0d8e4;
    padding-top: 20px;
  }}

  .signature-row {{
    display: flex;
    justify-content: flex-end;
    align-items: flex-end;
    gap: 40px;
  }}

  .signature-item {{
    text-align: center;
    font-size: 10pt;
  }}

  .signature-line {{
    display: block;
    width: 120px;
    border-bottom: 1px solid #333;
    margin-bottom: 6px;
    height: 32px;
  }}

  .footer-note {{
    text-align: center;
    font-size: 9pt;
    color: #aaa;
    margin-top: 24px;
  }}
</style>
</head>
<body>
<div class="page">

  <div class="header">
    <div>
      <div class="academy-name">○○○ 학원</div>
      <div class="academy-sub">Monthly Learning Report</div>
    </div>
    <div class="header-right">
      발행일: {report_month}<br>
      담당 교사 보고서
    </div>
  </div>

  <div class="report-title">월간 학습 리포트</div>

  <table class="info-table">
    <tr>
      <td class="label">학생 이름</td>
      <td class="value">{student_name}</td>
      <td class="label">학년</td>
      <td class="value">{grade}</td>
    </tr>
    <tr>
      <td class="label">과목</td>
      <td class="value">{subject}</td>
      <td class="label">작성 월</td>
      <td class="value">{report_month}</td>
    </tr>
    <tr>
      <td class="label">총 수업</td>
      <td class="value">{total_classes}회</td>
      <td class="label">출석</td>
      <td class="value">{attendance}회 ({attendance_rate}%)</td>
    </tr>
  </table>

  <div class="report-section-title">이달의 학습 리포트</div>

  <div class="report-body">{report_text}</div>

  <div class="signature-section">
    <div class="signature-row">
      <div class="signature-item">
        <span class="signature-line"></span>
        담당 교사
      </div>
      <div class="signature-item">
        <span class="signature-line"></span>
        원장
      </div>
    </div>
  </div>

  <div class="footer-note">
    본 리포트는 {report_month} 수업 관찰을 바탕으로 작성되었습니다.
  </div>

</div>
</body>
</html>"""


def create_pdf(data: PdfRequest) -> bytes:
    attendance_rate = round(data.attendance / data.total_classes * 100) if data.total_classes > 0 else 0

    html_content = PDF_TEMPLATE.format(
        student_name=data.student_name,
        grade=data.grade,
        subject=data.subject,
        report_month=data.report_month,
        total_classes=data.total_classes,
        attendance=data.attendance,
        attendance_rate=attendance_rate,
        report_text=data.report_text,
    )

    return HTML(string=html_content).write_pdf()
