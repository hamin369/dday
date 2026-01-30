import streamlit as st
from datetime import date

# 페이지 설정
st.set_page_config(page_title="나의 디데이 계산기", page_icon="📅")

st.title("📅 디데이(D-Day) 계산기")
st.write("중요한 날짜를 입력하면 남은 일수를 계산해 드립니다.")

st.divider() # 코드에서 --- 대신 사용하는 스트림릿 구분선 함수입니다.

# 입력 섹션
with st.container():
    event_name = st.text_input("이벤트 이름을 입력하세요", value="나의 특별한 날")
    target_date = st.date_input("목표 날짜를 선택하세요", value=date.today())

# 오늘 날짜 계산
today = date.today()
delta = target_date - today
days_left = delta.days

st.divider() # 또 하나의 구분선

# 결과 출력 섹션
st.subheader(f"결과: {event_name}")

if days_left > 0:
    st.success(f"**{event_name}**까지 **{days_left}일** 남았습니다! 🚀")
elif days_left == 0:
    st.balloons()
    st.info(f"바로 **오늘**입니다! 즐거운 하루 되세요! 🎉")
else:
    st.warning(f"이미 **{abs(days_left)}일**이 지났습니다. ⏳")

# 진행 바 (옵션: 오늘부터 100일 기준 진행도 시각화)
progress = min(max(100 - days_left, 0), 100) if days_left > 0 else 100
st.progress(progress / 100)