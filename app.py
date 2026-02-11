import streamlit as st
import random

# --- 페이지 설정 ---
st.set_page_config(page_title="우리 아이 영어 독해 DNA 진단", page_icon="🔍", layout="centered")

# --- 스타일링 ---
st.markdown("""
    <style>
    .main { background-color: #f8f9fa; }
    .stButton>button { width: 100%; border-radius: 10px; height: 3.5em; background-color: #007bff; color: white; font-weight: bold; margin-bottom: 10px; }
    .stProgress > div > div > div > div { background-color: #007bff; }
    .question-text { font-size: 1.25rem; font-weight: bold; margin-bottom: 25px; color: #333; line-height: 1.5; }
    .result-header { font-size: 1.8rem; font-weight: bold; color: #007bff; text-align: center; margin-bottom: 30px; }
    .fact-punch { background-color: #fff3f3; padding: 20px; border-left: 5px solid #ff4b4b; margin: 25px 0; border-radius: 8px; font-size: 0.95rem; line-height: 1.6; }
    .prescription-box { background-color: #eef7ff; padding: 20px; border-radius: 8px; border: 1px solid #cce5ff; margin-top: 20px; font-size: 0.95rem; line-height: 1.6; }
    .expert-note { background-color: #f1f3f5; padding: 20px; border-radius: 10px; margin-top: 30px; border: 1px dashed #adb5bd; }
    .footer-text { text-align: center; color: #868e96; font-size: 0.85rem; margin-top: 50px; }
    </style>
    """, unsafe_allow_html=True)

# --- 질문 데이터 ---
questions_data = [
    {
        "q": "1. 아이의 영어 문제집을 펼쳤을 때 가장 먼저 눈에 띄는 것은?",
        "options": [
            ("깨끗해도 너무 깨끗하다. (눈으로만 대충 읽고 답만 체크함)", "A"),
            ("모든 영어 단어 위에 한글 뜻이 빼곡하다. (단어만 다 알면 된다고 믿음)", "B"),
            ("해석이 안 되는 문장마다 별표나 '?'가 가득하다.", "C"),
            ("문장 속에 끊어 읽기나 핵심 주어/동사 표시가 논리적으로 되어 있다.", "D")
        ]
    },
    {
        "q": "2. 영어 숙제를 끝낸 아이의 책상 위, '사전(또는 폰)'의 위치는?",
        "options": [
            ("공부 내내 옆에 두고 계속 검색하며 풀고 있다.", "A"),
            ("모르는 단어가 나오면 바로 멈추고 찾아보느라 진도가 안 나간다.", "B"),
            ("다 풀고 나서 확인용으로만 아주 가끔 사용한다.", "C"),
            ("사전 없이도 구조를 보며 모르는 단어 뜻을 짐작하며 푼다.", "D")
        ]
    },
    {
        "q": "3. 틀린 문제를 다시 풀라고 했을 때 아이의 행동은?",
        "options": [
            ("'단어를 몰랐네'라며 단어 뜻만 확인하고 넘어간다.", "A"),
            ("'아, 이거 아는 건데 실수했다'라며 대충 다시 읽고 맞았다고 한다.", "B"),
            ("'해설지 봐도 이해가 안 가'라며 문법 설명을 다시 찾아본다.", "C"),
            ("'아, 여기서 문장이 꼬였네!'라며 구조적 실수를 찾아낸다.", "D")
        ]
    },
    {
        "q": "4. 지문을 읽기 시작한 지 5분 후, 아이의 모습은?",
        "options": [
            ("지문은 안 보고 멍하니 천장을 보거나 펜만 돌리고 있다.", "A"),
            ("'엄마, 이 문장 너무 길어!'라며 짜증 섞인 한숨을 내뱉는다.", "B"),
            ("분명 읽고는 있는데, 방금 읽은 내용을 기억 못 해서 다시 돌아간다.", "C"),
            ("조용히 집중해서 끝까지 읽고 문제 풀이까지 막힘없이 간다.", "D")
        ]
    },
    {
        "q": "5. 학원 숙제 중 '해석 써오기'가 있을 때 아이의 반응은?",
        "options": [
            ("한국말인데 한국말 같지 않은 이상한 외계어를 써놓는다.", "A"),
            ("소설을 쓴다. (원문에 없는 내용을 상상력으로 채움)", "B"),
            ("문법적으로는 맞는 것 같은데, 읽어보면 어색한 직역을 해둔다.", "C"),
            ("전문가 번역처럼 문장의 핵심을 명확하게 우리말로 옮긴다.", "D")
        ]
    },
    {
        "q": "6. 문법 문제를 틀렸을 때 아이가 하는 전형적인 핑계는?",
        "options": [
            ("'이 문법 용어가 뭔지 모르겠어. 들어본 적 없어.'", "A"),
            ("'공식은 외웠는데 문장에 적용하려니 하나도 안 보여.'", "B"),
            ("'읽어보니까 왠지 이게 답인 것 같었어.' (감에 의존)", "C"),
            ("'문장 구조(시그널)를 잘못 봐서 함정에 빠졌어.'", "D")
        ]
    },
    {
        "q": "7. 영어 시험지를 가져왔을 때, 틀린 문제들의 공통점은?",
        "options": [
            ("지문이 짧은 건 맞는데, 지문이 길어지면 여지없이 틀려온다.", "A"),
            ("문법 문제는 다 맞았는데, 독해 문제에서 어이없는 오역으로 틀린다.", "B"),
            ("'시간이 없어서 뒷부분은 읽지도 못했다'는 말이 단골 메뉴다.", "C"),
            ("고난도 킬러 문항도 구조를 잘 파악해서 정답률이 높다.", "D")
        ]
    },
    {
        "q": "8. 아이가 평소 '영어 공부하기 싫어'라고 말하는 진짜 이유는?",
        "options": [
            ("'단어 외우는 게 세상에서 제일 지루하고 고문 같아.'", "A"),
            ("'문법은 배워도 배워도 끝이 없고 무슨 말인지 모르겠어.'", "B"),
            ("'열심히 읽었는데 무슨 내용인지 하나도 이해가 안 가서 답답해.'", "C"),
            ("딱히 불만 없이 자기만의 학습 페이스를 잘 유지한다.", "D")
        ]
    },
    {
        "q": "9. 아이가 생각하는 본인의 영어 약점은 무엇인가요?",
        "options": [
            ("'나는 단어가 부족해서 해석이 안 돼.' (모든 걸 단어 탓)", "A"),
            ("'문법은 아는데 해석이랑 연결이 안 되는 것 같아.'", "B"),
            ("'글 읽는 속도가 너무 느려서 늘 시간에 쫓겨.'", "C"),
            ("'특별한 약점보다는 실전 감각을 더 키워야 할 것 같아.'", "D")
        ]
    },
    {
        "q": "10. 다른 과목 대비 영어 공부 시간을 보면?",
        "options": [
            ("시간은 제일 많이 쓰는데, 성적은 기복이 심하다.", "A"),
            ("공부한 만큼은 나오는데, 고득점으로 가는 벽을 못 넘는 느낌이다.", "B"),
            ("영어를 가장 만만하게 보다가 시험 때만 되면 당황한다.", "C"),
            ("효율적으로 공부하고 안정적인 점수를 받아온다.", "D")
        ]
    },
    {
        "q": "11. 아이가 '이 선생님 괜찮아'라고 할 때 그 이유는?",
        "options": [
            ("'선생님이 재미있고 숙제가 별로 없어.'", "A"),
            ("'단어를 빡세게 외우게 해줘서 뭔가 하는 것 같아.'", "B"),
            ("'복잡한 문장도 어떻게 읽어야 하는지 원리를 알려줘서 시원해.'", "C"),
            ("'시험에 나오는 포인트만 딱딱 집어줘서 편해.'", "D")
        ]
    },
    {
        "q": "12. 아이에게 영어 공부용 '마법 도구'를 준다면?",
        "options": [
            ("모든 단어를 자동으로 외워주는 안경", "A"),
            ("모든 문법 문제를 대신 풀어주는 펜", "B"),
            ("긴 문장을 짧게 잘라주는 가위", "C"),
            ("문장을 읽으면 머릿속에 그림이 그려지는 사탕", "D")
        ]
    }
]

# --- 세션 초기화 ---
if 'step' not in st.session_state:
    st.session_state.step = 0
    st.session_state.scores = {"A": 0, "B": 0, "C": 0, "D": 0}
    st.session_state.shuffled_options = []

# --- 메인 화면 ---
if st.session_state.step == 0:
    st.title("🔮 우리 아이 영어 독해 DNA 진단")
    st.subheader("옆에서 본 아이의 공부 흔적으로 파악하는 진단")
    st.write("---")
    st.write("어머님, 아이의 공부 뒷모습을 떠올리며 솔직하게 답해 주세요. 사소한 습관 하나에도 아이의 영어 운명이 담겨 있습니다.")
    if st.button("진단 시작하기"):
        st.session_state.step = 1
        st.rerun()

elif 1 <= st.session_state.step <= 12:
    idx = st.session_state.step - 1
    q_data = questions_data[idx]
    
    if len(st.session_state.shuffled_options) <= idx:
        opts = list(q_data["options"])
        random.shuffle(opts)
        st.session_state.shuffled_options.append(opts)
    
    current_opts = st.session_state.shuffled_options[idx]
    st.progress(st.session_state.step / 12)
    st.markdown(f"<p class='question-text'>{q_data['q']}</p>", unsafe_allow_html=True)
    
    for text, type_code in current_opts:
        if st.button(text, key=f"q{idx}_{text}"):
            st.session_state.scores[type_code] += 1
            st.session_state.step += 1
            st.rerun()

# --- 결과 페이지 ---
else:
    scores = st.session_state.scores
    res = max(scores, key=scores.get)
    st.balloons()
    st.markdown("<p class='result-header'>📊 우리 아이 독해 DNA 정밀 판독지</p>", unsafe_allow_html=True)
    
    if res == "A":
        st.header("👻 TYPE 1. [영혼 가출형 스캐너]")
        st.write("**\"글자는 종이요, 여백은 쉼터로다\"**")
        st.markdown("""
        **전문적 진단:** 이 유형의 아이들은 뇌의 '언어 처리 장치'가 꺼져 있는 상태입니다. 눈은 글자를 따라가지만, 뇌는 정보 처리를 거부하는 '인지적 태업' 중이죠. 이는 공부 의지의 문제라기보다, 문장이 어떻게 시작되고 어디서 끝나는지 알려주는 **'내비게이션(Signal)'**이 아예 없어서 발생하는 현상입니다.
        
        <div class='fact-punch'>
        <b>학부모 관찰 팩트폭격:</b> 어머님, 아이가 지문을 읽는 게 아니라 사실은 <b>'종이를 감상'</b>하고 있는 겁니다. 지우개 가루가 없는 이유는 고민조차 하지 않았기 때문이고, 멍하니 천장을 보는 건 뇌가 "난 여기서 나갈래!"라고 외치는 신호입니다. 이대로 두면 영어는 아이에게 '외계어' 그 이상도 이하도 아니게 됩니다.
        </div>
        <div class='prescription-box'>
        <b>🩺 처방:</b> 지금 이 아이에게 필요한 건 '열공'이 아니라 <b>'안경'</b>입니다. 문법 공식이 아니라, 문장에서 주어와 동사라는 뼈대를 0.5초 만에 발라내는 '시그널 인지법'부터 주입해야 합니다. 뇌가 정보를 처리할 수 있는 최소한의 설계도를 그려주는 것, 그것이 변화의 시작입니다.
        </div>
        """, unsafe_allow_html=True)

    elif res == "B":
        st.header("⛓️ TYPE 2. [단어 감옥의 수감자]")
        st.write("**\"나무 하나하나의 성별까지 따지다 숲에서 길을 잃다\"**")
        st.markdown("""
        **전문적 진단:** 전형적인 '하향식 정보 처리(Bottom-up) 중독' 상태입니다. 모든 에너지를 개별 단어의 뜻을 소환하는 데 탕진합니다. 단어 10개의 뜻을 다 알아도, 그 10개가 모여 만드는 하나의 '논리'를 엮어내지 못합니다. 정보가 조각조각 흩어져 있으니 문장이 조금만 길어져도 뇌가 과부하로 멈춰버리는 것이죠.
        
        <div class='fact-punch'>
        <b>학부모 관찰 팩트폭격:</b> 어머님, 아이의 문제집이 알록달록한 건 공부를 잘해서가 아니라 <b>'불안해서'</b>입니다. 모든 단어 위에 한글 뜻을 적어놓는 건, 문장을 읽는 법을 모르니 단어라는 '밧줄'이라도 붙잡고 싶은 심정인 거예요. 만약 단어 뜻만 다 안다고 영어를 잘하는 거라면, 영어 사전이 세상에서 가장 재미있는 소설책이 되어야 하지 않을까요?
        </div>
        <div class='prescription-box'>
        <b>🩺 처방:</b> 이제 그 '단어 밧줄'을 끊어줘야 합니다. 단어의 뜻에 매몰되지 않고, <b>문장 구조라는 큰 줄기(Signal)</b>를 타고 흐르듯 읽는 법을 가르쳐야 합니다. 단어 한두 개를 몰라도 전체 의미를 관통하는 '시그널 독해'가 들어가는 순간, 아이의 독해 속도는 5배 이상 빨라집니다.
        </div>
        """, unsafe_allow_html=True)

    elif res == "C":
        st.header("🧩 TYPE 3. [문법 미아형 지식인]")
        st.write("**\"설계도 부품은 다 아는데, 집은 못 짓는 건축학개론 F학점\"**")
        st.markdown("""
        **전문적 진단:** '지식의 파편화' 증상입니다. 관계대명사, 분사구문 등 어려운 문법 용어는 유창하게 읊지만, 정작 그 문법이 문장에서 어떤 '해석의 이정표' 역할을 하는지는 모릅니다. 문법을 '문제 풀이용 공식'으로만 배웠기 때문에 발생하는 비극이죠. 지식은 고급인데 해석은 초보 수준에 머물러 있는 비효율의 극치입니다.
        
        <div class='fact-punch'>
        <b>학부모 관찰 팩트폭격:</b> 어머님, 아이가 "문법은 아는데 해석이 안 돼"라고 하는 건 "운전면허 이론은 만점인데 주행은 못 하겠어"라는 말과 똑같습니다. 공식은 외웠는데 실제 도로(지문)에 나가면 표지판(Signal)을 못 읽는 거예요. 이 아이들은 성실해서 더 안타깝습니다. 본인이 아는 지식이 쓸모없다고 느껴지는 순간, 영어와 영영 이별하게 될지도 모릅니다.
        </div>
        <div class='prescription-box'>
        <b>🩺 처방:</b> 죽어있는 문법 지식을 <b>'살아있는 해석 도구'</b>로 전환해야 합니다. 복잡한 문법 용어를 버리고, 그 문법이 문장에서 주는 <b>'해석의 신호'</b>에만 집중해야 합니다. "아, 이게 그 뜻이었어?"라는 탄성이 나오는 순간, 아이의 영어는 비로소 날개를 답니다.
        </div>
        """, unsafe_allow_html=True)

    else:
        st.header("🏄 TYPE 4. [시그널 마스터]")
        st.write("**\"영어 지문의 파도를 타는 목동의 서퍼(Surfer)\"**")
        st.markdown("""
        **전문적 진단:** **'구조적 직관력'**이 완성된 상태입니다. 문장을 읽을 때 단어의 나열이 아니라 의미 단위(Chunk)로 정보를 받아들입나다. 특히 시그널(접속사, 준동사 등)을 만났을 때 뒤에 올 내용을 미리 예측하는 '예측 독해'가 가능합니다. 인지 에너지를 최소화하면서 효과는 극대화하는 가장 이상적인 독해 DNA를 가졌습니다.
        
        <div class='fact-punch'>
        <b>학부모 관찰 팩트폭격:</b> 어머님, 축하드립니다. 이 아이는 목동의 유니콘 같은 존재입니다. 겉으로 보기엔 대충 읽는 것 같고 문제집도 깔끔해 보이지만, 머릿속에서는 이미 문장의 뼈대와 살이 실시간으로 분리되고 있습니다. 다만, 이런 아이들은 자만심에 빠져 고난도 '논리 추론'에서 미끄러질 수 있으니 주의가 필요합니다.
        </div>
        <div class='prescription-box'>
        <b>🩺 처방:</b> 이제는 '정확도'를 넘어 <b>'압도적인 효율'</b>을 추구해야 합니다. 상위 0.1%만이 아는 특수 구문과 도치 구문까지 마스터하여, 수능 영어뿐만 아니라 원서 독해에서도 원어민급 속도를 낼 수 있도록 다듬어줘야 합니다.
        </div>
        """, unsafe_allow_html=True)

    st.markdown(f"""
    <div class='expert-note'>
    <b>📢 [학부모님을 위한 전문가의 한마디]</b><br>
    "어머님, 아이의 시험지 점수만 보고 다그치지 마세요. 아이가 문장을 대하는 '태도와 흔적' 속에 모든 해답이 있습니다. 단어 탓, 머리 탓을 하기 전에 '읽는 방식'이 고장 난 것은 아닌지 먼저 점검해 보셔야 합니다."
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")
    st.markdown("<p style='text-align: center; font-weight: bold;'>[목동 리셋 플러스 영어 제공]</p>", unsafe_allow_html=True)
    st.markdown("<p style='text-align: center; font-size: 0.8rem; color: #868e96;'>본 진단은 간이 진단이므로, 정확한 분석과 정밀 진단은 가까운 학원이나 집 근처 전문 학원에서 상담하시길 권장합니다.</p>", unsafe_allow_html=True)
    
    if st.button("테스트 다시 하기"):
        st.session_state.step = 0
        st.session_state.scores = {"A": 0, "B": 0, "C": 0, "D": 0}
        st.session_state.shuffled_options = []
        st.rerun()
