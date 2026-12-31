"""ENERGY SCAN 1단계: 화면과 페이지 이동. 아직 데이터를 읽거나 저장하지 않습니다."""
import streamlit as st

st.set_page_config(page_title="ENERGY SCAN", page_icon="⚡", layout="wide")

# 페이지의 제목과 빈 화면 안내를 한 곳에서 관리합니다.
PAGES = {
    "메인 대시보드": "학교 전체의 전력 사용량과 낭비 의심 알림을 확인합니다.",
    "교실별 에너지 분석": "교실별·시간대별·기기별 전력 사용을 비교합니다.",
    "AI 에너지 낭비 탐지": "평소 사용 패턴과 재실 정보를 바탕으로 확인이 필요한 소비를 찾습니다.",
    "AI 에너지 절약 추천": "탐지 근거를 확인하고, 제안된 절약 조치의 실천 여부를 기록합니다.",
    "에너지 절약 성과": "기록된 사용량 변화와 예상 절감량을 구분해서 확인합니다.",
}


def render_dashboard():
    """수집 전에는 0이 아닌 ‘데이터 없음’을 표시합니다."""
    with st.container(border=True):
        st.metric("전체 교실의 당일 전력 사용량", "데이터 없음")
        st.metric("낭비 의심 교실 수", "데이터 없음")
        st.metric("전날 대비 전력 사용량 변화", "데이터 없음")
    for title in ("시간대별 전력 소비", "교실별 전력 사용량 비교", "최근 AI 분석 알림"):
        with st.container(border=True):
            st.subheader(title)
            st.caption("표시할 데이터가 없습니다.")


with st.sidebar:
    st.title("⚡ ENERGY SCAN")
    st.caption("학교 교실 에너지 관리")
    page = st.radio("페이지 이동", tuple(PAGES))
    st.divider()
    st.caption("SDG 7 · SDG 12 · SDG 13")

st.title(page)
st.write(PAGES[page])
if page == "메인 대시보드":
    render_dashboard()
else:
    st.info("아직 연결된 데이터가 없습니다. 이 페이지는 후속 단계에서 연동됩니다.")
st.caption("1단계 · 화면 및 탐색 구조")
