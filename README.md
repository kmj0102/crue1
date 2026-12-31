# 우리 집 전력계산기
가전제품별 월 전력 사용량과 사용시간 단축에 따른 절감량을 비교합니다. UN SDG 7.3을 참고했습니다.

1. ZIP을 풀고 `app.py`, `energy.py`, `requirements.txt`, `README.md`를 GitHub 공개 저장소 최상위에 올립니다.
2. https://share.streamlit.io 에서 GitHub 계정을 연결하고 새 앱을 만듭니다.
3. 저장소, 브랜치, `app.py`를 선택하고 Deploy를 누릅니다.

서버 설정, DB, API 키 없이 실행됩니다. 입력값은 자동 저장되지 않습니다. 전력량은 W × 하루 사용시간 × 월 사용일수 ÷ 1,000으로 단순 추정합니다.
