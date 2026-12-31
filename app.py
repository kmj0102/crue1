import streamlit as st

st.set_page_config(page_title='오늘의 초록 선택', page_icon='🌱')
st.title('🌱 오늘의 초록 선택')
st.caption('SDG 12 · 책임 있는 소비와 생산')
st.markdown('오늘 실천한 행동을 체크하고, 내일 이어갈 행동 하나를 골라보세요.')
st.markdown('[UN 지속가능발전목표 12 알아보기](https://sdgs.un.org/goals/goal12)')

actions = (
    '장보기 전에 냉장고를 확인했어요',
    '먹을 만큼만 담거나 주문했어요',
    '일회용품 대신 다회용품을 사용했어요',
    '쓰레기를 지역 기준에 맞게 분리배출했어요',
    '새로 사는 대신 빌리거나 수리했어요',
)

st.header('오늘의 실천')
done = [action for i, action in enumerate(actions) if st.checkbox(action, key=f'action_{i}')]
st.progress(len(done) / len(actions), text=f'{len(done)} / {len(actions)}개 실천')

st.header('내일의 목표')
remaining = [action for action in actions if action not in done]
if not remaining:
    st.success('오늘의 실천을 모두 완료했어요. 내일도 이어가고 싶은 행동을 골라보세요!')
goal = st.selectbox('내일 실천할 행동', remaining or actions, index=None, placeholder='행동 하나를 골라주세요')

report = ['# 오늘의 초록 선택', '', f'완료: {len(done)}/{len(actions)}개', '', '## 오늘의 실천']
report += [f'- [{"x" if action in done else " "}] {action}' for action in actions]
report += ['', '## 내일의 목표', goal or '아직 선택하지 않음']
st.download_button('실천 기록 다운로드', '\n'.join(report), file_name='green-actions.md', mime='text/markdown')
st.caption('기록은 자동 저장되지 않아요. 보관하려면 페이지를 닫기 전에 다운로드하세요. 완료율은 실천 항목 수이며, 환경 영향의 측정값은 아닙니다.')
