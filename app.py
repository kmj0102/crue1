import streamlit as st
from energy import monthly_kwh

st.set_page_config(page_title='우리 집 전력계산기', page_icon='⚡')
st.title('⚡ 우리 집 전력계산기')
st.caption('SDG 7.3 · 에너지 효율 높이기')
st.write('가전제품의 소비전력과 사용시간을 입력해 한 달 사용량을 비교해 보세요. 줄일 시간을 바꿔보면 어떤 제품부터 조정할지 판단할 수 있어요.')
count = st.number_input('비교할 가전제품 수', 1, 10, 3)
rate = st.number_input('비교용 전력 단가 (원/kWh, 선택)', min_value=0.0, value=0.0, step=10.0, help='0이면 금액을 표시하지 않아요. 실제 청구액이 아닌 단순 환산에만 사용해요.')
rows = []
for i in range(count):
    with st.expander(f'가전제품 {i+1}', expanded=i == 0):
        name = st.text_input('제품 이름', placeholder='예: 제습기', key=f'name{i}').strip()
        a, b = st.columns(2)
        w = a.number_input('소비전력 (W)', 0.0, 100000.0, step=10.0, key=f'w{i}')
        h = b.number_input('사용하는 날의 하루 평균 사용시간', 0.0, 24.0, step=0.25, key=f'h{i}')
        days = a.number_input('한 달 사용일수', 0, 31, 30, key=f'd{i}')
        cut = b.number_input('하루에 줄일 시간', 0.0, 24.0, step=0.25, key=f'c{i}')
        if cut > h:
            st.warning('줄일 시간이 현재 사용시간보다 길어, 현재 사용시간까지만 반영했어요.')
        if w and h and days:
            before = monthly_kwh(w, h, days)
            saved = monthly_kwh(w, min(cut, h), days)
            rows.append((name or f'가전제품 {i+1}', before, saved))
if rows:
    total = sum(r[1] for r in rows)
    saving = sum(r[2] for r in rows)
    a, b, c = st.columns(3)
    a.metric('현재 월 사용량', f'{total:,.2f} kWh')
    b.metric('조정 후 월 사용량', f'{total-saving:,.2f} kWh')
    c.metric('월 절감 예상량', f'{saving:,.2f} kWh')
    if rate:
        st.metric('월 절감량 금액 환산', f'{saving*rate:,.0f}원')
    st.dataframe([{'제품':n, '월 사용량 (kWh)':round(v,2), '월 절감량 (kWh)':round(s,2)} for n,v,s in sorted(rows,key=lambda r:r[1],reverse=True)], hide_index=True)
else:
    st.info('제품의 소비전력, 사용시간, 사용일수를 입력하면 결과가 표시돼요.')
st.caption('일정한 소비전력을 가정한 추정치예요. 냉장고나 에어컨처럼 전력이 달라지는 제품은 평균 실측 전력을 사용하면 더 정확합니다. 금액은 입력 단가를 곱한 값이며 실제 요금이나 누진제는 반영하지 않습니다.')
st.markdown('[UN SDG 7 알아보기](https://sdgs.un.org/goals/goal7)')
