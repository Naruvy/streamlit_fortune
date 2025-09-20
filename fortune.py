import streamlit as st
import random
import datetime
import requests

# 페이지 설정
st.set_page_config(page_title="오늘의 운세 뽑기 앱 (하루 1번 고정)", page_icon="🔮")

# API 키 설정 (여기에 실제 API 키를 입력하세요)
API_KEY = "MSGVIwv/15Kn24Q6/5rBzw==r2oFhUMUtOZs6WSb"  # 실제 API Ninjas API 키로 교체

# 별자리 운세 API 호출 함수
@st.cache_data(ttl=24*3600)  # 24시간 캐시
def get_horoscope(sign):
    """별자리 운세를 API에서 가져오는 함수 (영어)"""
    
    try:
        # 1. API Ninjas (가장 좋은 품질)
        headers = {
            'X-Api-Key': API_KEY
        }
        url = f"https://api.api-ninjas.com/v1/horoscope?zodiac={sign}"
        response = requests.get(url, headers=headers, timeout=10)
        
        if response.status_code == 200:
            data = response.json()
            return data['horoscope']
    except:
        pass
    
    try:
        # 2. Horoscope API 백업 (완전 무료)
        url = f"https://horoscope-app-api.vercel.app/api/v1/get-horoscope/daily?sign={sign}&day=today"
        response = requests.get(url, timeout=10)
        
        if response.status_code == 200:
            data = response.json()
            return data['data']['horoscope_data']
    except:
        pass
    
    try:
        # 3. GitHub Horoscope API 백업 (완전 무료)
        url = f"http://horoscope-api.herokuapp.com/horoscope/today/{sign}"
        response = requests.get(url, timeout=10)
        
        if response.status_code == 200:
            data = response.json()
            return data['horoscope']
    except:
        pass
    
    # 모든 API 실패시 기본 메시지
    return "Today the stars have something special planned for you. Stay positive and embrace new opportunities! ⭐"

# 별자리 목록
zodiac_signs = {
    "양자리": "aries",
    "황소자리": "taurus", 
    "쌍둥이자리": "gemini",
    "게자리": "cancer",
    "사자자리": "leo",
    "처녀자리": "virgo",
    "천칭자리": "libra",
    "전갈자리": "scorpio",
    "사수자리": "sagittarius",
    "염소자리": "capricorn",
    "물병자리": "aquarius",
    "물고기자리": "pisces"
}

# 타이틀 꾸미기
st.markdown('<h1 style="color: #DCA2FF;">🔮 오늘의 운세 뽑기 앱</h1>', unsafe_allow_html=True)
st.markdown('<h2 style="color: #60A3FF;">하루에 한 번, 나만의 운세를 확인해보세요!</h2>', unsafe_allow_html=True)

# 오늘 날짜 가져오기
today = datetime.date.today()
weekday = today.weekday()  # 0=월, 6=일

# 요일별 테마 색상 (파스텔톤~강렬톤)
themes = [
    {  # 월요일 (네온/형광펜)
        "study": "#39FF14",   # 네온 그린
        "health": "#FF3131",  # 네온 레드
        "love": "#FFD700",    # 형광 옐로우
        "item": "#1E90FF",    # 강한 블루
        "score": "#FF69B4",   # 형광 핑크
        "horoscope": "#00FFFF"  # 네온 시안
    },
    {  # 화요일 (가을 느낌, 붉은/주황/노랑)
        "study": "#FF4500",  # 오렌지 레드
        "health": "#FF8C00", # 다크 오렌지
        "love": "#FFA500",   # 주황
        "item": "#FFD700",   # 골드
        "score": "#FF6347",  # 토마토 레드
        "horoscope": "#FF1493"  # 딥 핑크
    },
    {  # 수요일 (침착 파스텔 블루톤)
        "study": "#87CEFA",  # 라이트 스카이 블루
        "health": "#00CED1", # 다크 터콰이즈
        "love": "#7B68EE",   # 미디엄 슬레이트 블루
        "item": "#AFEEEE",   # 팔로린 블루
        "score": "#6495ED",  # 콘월 블루
        "horoscope": "#9370DB"  # 미디엄 퍼플
    },
    {  # 목요일 (갈색/목성 느낌)
        "study": "#8B4513",  # 새들 브라운
        "health": "#A0522D", # 시에나
        "love": "#D2691E",   # 초콜릿 브라운
        "item": "#CD853F",   # 퍼퍼플 브라운
        "score": "#A0522D",  # 시에나 반복
        "horoscope": "#8B008B"  # 다크 마젠타
    },
    {  # 금요일 (보석 느낌)
        "study": "#B9F2FF",  # 다이아몬드 블루
        "health": "#E0115F", # 루비 레드
        "love": "#50C878",   # 에메랄드 그린
        "item": "#0F52BA",   # 사파이어 블루
        "score": "#FFC87C",  # 토파즈
        "horoscope": "#9932CC"  # 다크 오키드
    },
    {  # 토요일 (자연 풍경)
        "study": "#228B22",  # 포레스트 그린
        "health": "#00BFFF", # 딥 스카이 블루
        "love": "#7CFC00",   # 라임 그린
        "item": "#87CEEB",   # 스카이 블루
        "score": "#4682B4",  # 스틸 블루
        "horoscope": "#32CD32"  # 라임 그린
    },
    {  # 일요일 (집콕, 낮은 채도)
        "study": "#A0522D",  # 시에나
        "health": "#556B2F", # 다크 올리브
        "love": "#8B4513",   # 새들 브라운
        "item": "#6B8E23",   # 올리브 그린
        "score": "#CD853F",  # 퍼퍼플 브라운
        "horoscope": "#8B4513"  # 새들 브라운
    }
]
theme = themes[weekday]

# 유저 이름 입력받기
name = st.text_input("이름을 입력하세요 (선택)", "")

# 별자리 선택
zodiac_sign = st.selectbox("별자리를 선택하세요", list(zodiac_signs.keys()))

# 랜덤 시드: 오늘 날짜 + 이름
seed_value = str(today) + name
random.seed(seed_value)

# 카드 스타일 CSS (요일 테마 적용)
st.markdown(f"""
    <style>
    .card {{
        border-radius: 15px;
        padding: 20px;
        margin: 15px 0;
        box-shadow: 2px 2px 10px rgba(0,0,0,0.1);
        color: white;
    }}
    .study {{ background-color: {theme['study']}; }}
    .health {{ background-color: {theme['health']}; }}
    .love {{ background-color: {theme['love']}; }}
    .item {{ background-color: {theme['item']}; }}
    .score {{ background-color: {theme['score']}; }}
    .horoscope {{ background-color: {theme['horoscope']}; }}
    .title {{
        font-size: 20px;
        font-weight: bold;
    }}
    .content {{
        font-size: 16px;
        margin-top: 5px;
    }}
    </style>
""", unsafe_allow_html=True)

if st.button("오늘의 운세 보기 ✨"):
    # 운세가 표시되면 상태 업데이트
    st.session_state.show_fortune = True
    st.session_state.last_name = name
    st.session_state.last_zodiac = zodiac_sign
    
    # 오늘 날짜 & 이름 표시
    st.markdown(f"""
    <h3 style="text-align:center; color:#444;">
        📅 오늘 날짜: {today.strftime("%Y년 %m월 %d일")}
    </h3>
    """, unsafe_allow_html=True)

    if name:
        st.markdown(f"""
        <h3 style="text-align:center; color:#666;">
            🙋 {name} 님의 오늘 운세 ({zodiac_sign})
        </h3>
        """, unsafe_allow_html=True)
    else:
        st.markdown(f"""
        <h3 style="text-align:center; color:#666;">
            🙋 오늘의 운세 ({zodiac_sign})
        </h3>
        """, unsafe_allow_html=True)

    # 운세 데이터
    공부운 = [
        "오늘은 집중력이 잘 발휘될 거야 📚",
        "조금 산만할 수 있으니 계획을 세워봐 📝",
        "공부보다 휴식이 필요한 하루일 수도 있어 😴",
        "친구와 함께 공부하면 효과가 좋을 거야 👯"
    ]
    건강운 = [
        "에너지가 넘치는 하루! 운동하기 딱 좋아 💪",
        "몸이 무겁다면 물 많이 마셔 🌊",
        "달콤한 간식을 조심해야 해 🍩",
        "가벼운 스트레칭으로 기분이 좋아질 거야 🤸"
    ]
    연애운 = [
        "좋아하는 사람에게 좋은 일이 생길지도? 💖",
        "친구와의 관계에서 따뜻함을 느낄 거야 🤝",
        "솔직한 대화가 필요한 순간! 🗣️",
        "오늘은 그냥 혼자가 더 편할 수도 있어 😌"
    ]
    아이템리스트 = [
        "행운의 연필 ✏️",
        "파란색 양말 🧦",
        "핸드폰 고리 📱",
        "초콜릿 🍫",
        "책 한 권 📖",
        "동전 💰"
    ]
    점수 = random.randint(60, 100)

    # 별자리 운세 가져오기
    with st.spinner("⭐ 별자리 운세를 가져오고 있어요..."):
        horoscope_text = get_horoscope(zodiac_signs[zodiac_sign])

    # 카드 출력
    st.markdown(f"""
    <div class="card horoscope">
        <div class="title">⭐ {zodiac_sign} 운세</div>
        <div class="content">{horoscope_text}</div>
    </div>
    <div class="card study">
        <div class="title">📚 공부운</div>
        <div class="content">{random.choice(공부운)}</div>
    </div>
    <div class="card health">
        <div class="title">💪 건강운</div>
        <div class="content">{random.choice(건강운)}</div>
    </div>
    <div class="card love">
        <div class="title">💖 연애운</div>
        <div class="content">{random.choice(연애운)}</div>
    </div>
    <div class="card item">
        <div class="title">🍀 오늘의 행운 아이템</div>
        <div class="content">{random.choice(아이템리스트)}</div>
    </div>
    <div class="card score">
        <div class="title">⭐ 오늘의 점수</div>
        <div class="content">{점수}점</div>
    </div>
    """, unsafe_allow_html=True)