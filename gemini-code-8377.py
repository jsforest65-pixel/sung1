import streamlit as st

# --- 1. 페이지 기본 설정 ---
st.set_page_config(
    page_title="스마트 조명 계산기",
    page_icon="💡",
    layout="centered"
)

# --- 2. 디자인(CSS) 적용 ---
st.markdown("""
    <style>
    .stApp { background-color: #fafbfc; font-family: 'Pretendard', 'Malgun Gothic', sans-serif; }
    .result-card { background-color: #ffffff; padding: 40px 20px; border-radius: 15px; box-shadow: 0 4px 12px rgba(0,0,0,0.05); text-align: center; border: 1px solid #e1e4e8; margin-top: 20px; margin-bottom: 20px; }
    .result-label { color: #6c757d; font-size: 18px; margin-bottom: 5px; }
    .result-value { color: #2c3e50; font-size: 42px; font-weight: 900; margin-top: 0; margin-bottom: 25px; }
    .highlight-blue { color: #0056b3; }
    .highlight-orange { color: #fd7e14; }
    .color-box { height: 200px; border-radius: 12px; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center; border: 1px solid #e1e4e8; box-shadow: 0 2px 8px rgba(0,0,0,0.03); padding: 20px; margin-bottom: 30px; }
    .color-title { font-size: 20px; font-weight: bold; color: #2c3e50; margin-bottom: 10px; }
    .color-desc { font-size: 15px; color: #495057; word-break: keep-all; }
    </style>
""", unsafe_allow_html=True)

# --- 3. 헤더 영역 ---
st.title("💡 우리 집에 딱 맞는 조명 찾기")
st.write("공간과 면적을 입력하시면 필요한 총 전력과 밝기를 계산해 드립니다.")
st.markdown("---")

# --- 4. 사용자 입력 ---
col1, col2 = st.columns(2)
with col1:
    space = st.selectbox("어느 공간의 조명이 필요하신가요?", ("거실", "방", "주방"))
with col2:
    area = st.number_input("해당 공간의 면적을 입력해주세요 (평)", min_value=1.0, max_value=100.0, value=10.0, step=1.0)

st.markdown("---")

# --- 5. 조명 계산 기준 데이터 ---
light_criteria = {
    "거실": {"watt": 15, "lumen": 1500},
    "방": {"watt": 10, "lumen": 1000},
    "주방": {"watt": 12, "lumen": 1200}
}

# --- 6. 계산 및 화면 출력 ---
# 주의: if문 아래의 코드들은 반드시 스페이스바 4칸으로 들여쓰기가 되어 있어야 합니다.
if st.button("맞춤 조명 계산하기", type="primary", use_container_width=True):
    
    # 전력 및 밝기 계산
    total_watt = int(area * light_criteria[space]["watt"])
    total_lumen = int(area * light_criteria[space]["lumen"])
    
    # 계산 결과 출력 (에러 해결 부분: f-string과 변수 바인딩 완벽 적용)
    st.markdown(f"""
        <div class="result-card">
            <h3 style="color: #495057; margin-bottom: 30px;"><b>{area}평 {space}</b> 추천 조명 스펙</h3>
            
            <p class="result-label">필요한 총 소비 전력</p>
            <p class="result-value highlight-blue">{total_watt} W</p>
            
            <p class="result-label">적정 밝기</p>
            <p class="result-value highlight-orange">{total_lumen:,} 루멘(lm)</p>
        </div>
    """, unsafe_allow_html=True)
    
    # --- 7. 색온도 비교 시각적 UI ---
    st.subheader("🎨 주광색(6500K) vs 주백색(4000K) 비교하기")
    color_col1, color_col2 = st.columns(2)
    
    with color_col1:
        st.markdown("""
            <div class="color-box" style="background-color: #F4F6FF;">
                <div class="color-title">주광색 (6500K)</div>
                <div class="color-desc">쨍하고 환한 빛<br>(학습, 집중용)</div>
            </div>
        """, unsafe_allow_html=True)

    with color_col2:
        st.markdown("""
            <div class="color-box" style="background-color: #FFF5E1;">
                <div class="color-title">주백색 (4000K)</div>
                <div class="color-desc">눈이 편안하고 따뜻한 빛<br>(휴식, 거실용)</div>
            </div>
        """, unsafe_allow_html=True)
    
    # --- 8. 가든앤홈 스마트스토어 링크 버튼 ---
    st.link_button("🛒 가든앤홈 맞춤 제품 보러가기", "https://smartstore.naver.com/", type="secondary", use_container_width=True)