# 학원 월간 리포트 자동 생성기

학원 선생님이 관찰 메모를 입력하면 Claude AI가 학부모 월간 리포트를 작성하고 PDF로 저장해주는 웹앱입니다.

## 실행 방법

```bash
pip install -r requirements.txt
# backend/.env 파일에 ANTHROPIC_API_KEY=your-key 입력
uvicorn backend.main:app --reload
```

브라우저에서 `http://localhost:8000` 접속
