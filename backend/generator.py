import anthropic
from .models import ReportInput

SYSTEM_PROMPT = """당신은 학원 선생님을 대신해 학부모에게 보내는 월간 학습 리포트를 작성하는 전문가입니다.

작성 규칙:
- 문체: 정중하고 따뜻하되 과도한 칭찬 없이 사실 중심
- 분량: 500~700자
- 구성: 이번 달 학습 내용 → 성취 및 보완점 → 다음 달 방향
- 절대 금지: "열심히 했습니다", "잘 따라왔습니다" 같은 공허한 표현
- AI 티 나지 않게. 선생님이 직접 관찰한 것처럼 구체적으로
- 출력은 리포트 본문만"""


def build_user_message(data: ReportInput) -> str:
    score_line = f"- 시험 점수: {data.test_score}" if data.test_score else ""
    additional_line = f"- 추가 전달사항: {data.additional_note}" if data.additional_note else ""
    attendance_rate = round(data.attendance / data.total_classes * 100) if data.total_classes > 0 else 0

    lines = [
        f"학생 이름: {data.student_name}",
        f"학년: {data.grade}",
        f"과목: {data.subject}",
        f"작성 월: {data.report_month}",
        f"이번 달 진도: {data.monthly_progress}",
    ]
    if score_line:
        lines.append(score_line)
    lines.append(f"수업 출석: {data.total_classes}회 중 {data.attendance}회 출석 ({attendance_rate}%)")
    lines.append(f"선생님 관찰 메모: {data.teacher_note}")
    if additional_line:
        lines.append(additional_line)

    return "\n".join(lines)


async def generate_report(data: ReportInput) -> str:
    client = anthropic.Anthropic()

    message = client.messages.create(
        model="claude-opus-4-5",
        max_tokens=1024,
        system=SYSTEM_PROMPT,
        messages=[
            {"role": "user", "content": build_user_message(data)}
        ],
        timeout=30.0,
    )

    return message.content[0].text
