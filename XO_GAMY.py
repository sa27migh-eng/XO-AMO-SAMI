import streamlit as st
import random

# إعدادات الصفحة والألوان المريحة للعين
st.set_page_config(page_title="لعبة XO الحديثة", page_icon="❌", layout="centered")

# تصميم الثيم المريح للعين (أخضر باستيل هادئ وبيج رملي)
st.markdown("""
   <style>
        .stApp { background-color: #fcfbfa; }
        
        /* تصفير الفراغات الأفقية (بين الأعمدة) */
        [data-testid="stHorizontalBlock"] {
            max-width: 300px !important;
            margin: 0 auto !important;
            gap: 0 !important; 
        }
        
        /* تصفير الفراغات العمودية (بين الأسطر) */
        [data-testid="stVerticalBlock"] {
            gap: 0 !important;
        }
        div.element-container {
            margin-bottom: 0 !important;
        }
        [data-testid="column"] {
            padding: 0 !important;
        }

        .title { color: #344437; text-align: center; font-family: 'Arial'; font-weight: bold; margin-bottom: 20px; }
        .status { text-align: center; font-size: 20px; color: #4a5d4e; margin-bottom: 20px; font-weight: bold; }
        
        /* تصميم الأزرار */
        div.stButton > button {
            background-color: #e6dfd5; 
            color: #2c2520; 
            border: 2px solid #bdab9c;
            border-radius: 0px !important; 
            min-width: 100px !important; 
            max-width: 100px !important;
            height: 100px !important; 
            font-size: 35px !important; 
            font-weight: bold;
            margin: 0px !important;
            padding: 0px !important;
            display: block;
        }
        div.stButton > button:hover { background-color: #d1e0d5; border-color: #8fa895; color: #27382b; }
        </style>
         
    
""", unsafe_allow_html=True)

st.markdown("<h1 class='title'>🎮 xo from amo sami</h1>", unsafe_allow_html=True)

# إدارة حالة اللعبة (Session State)
if 'board' not in st.session_state:
    st.session_state.board = [" "] * 9
if 'current_player' not in st.session_state:
    st.session_state.current_player = "X"
if 'winner' not in st.session_state:
    st.session_state.winner = None

# خيارات اللعبة في القائمة الجانبية
st.sidebar.header("⚙️ إعدادات اللعبة")
mode = st.sidebar.radio("اختر نمط اللعب:", ["لاعبين (2 Players)", "ضد الكمبيوتر (VS Computer)"])
if mode == "ضد الكمبيوتر (VS Computer)":
    difficulty = st.sidebar.selectbox("مستوى الصعوبة:", ["سهل (Easy)", "متوسط (Medium)", "صعب جداً (Minimax)"])

# دالة التحقق من الفوز
def check_winner(board):
    win_rows = [(0,1,2), (3,4,5), (6,7,8), (0,3,6), (1,4,7), (2,5,8), (0,4,8), (2,4,6)]
    for r in win_rows:
        if board[r[0]] == board[r[1]] == board[r[2]] != " ":
            return board[r[0]]
    if " " not in board:
        return "تعادل"
    return None

# ذكاء اصطناعي للكمبيوتر
def minimax(board, depth, is_maximizing):
    res = check_winner(board)
    if res == "O": return 1
    if res == "X": return -1
    if res == "تعادل": return 0
    
    if is_maximizing:
        best_score = -float('inf')
        for i in range(9):
            if board[i] == " ":
                board[i] = "O"
                score = minimax(board, depth + 1, False)
                board[i] = " "
                best_score = max(score, best_score)
        return best_score
    else:
        best_score = float('inf')
        for i in range(9):
            if board[i] == " ":
                board[i] = "X"
                score = minimax(board, depth + 1, True)
                board[i] = " "
                best_score = min(score, best_score)
        return best_score

def get_computer_move():
    empty_cells = [i for i, cell in enumerate(st.session_state.board) if cell == " "]
    if not empty_cells: return
    
    if difficulty == "سهل (Easy)":
        return random.choice(empty_cells)
        
    elif difficulty == "متوسط (Medium)":
        if random.random() > 0.5:
            # محاولة الفوز أو الحظر وإلا حركة عشوائية
            for p in ["O", "X"]:
                for i in empty_cells:
                    temp_board = list(st.session_state.board)
                    temp_board[i] = p
                    if check_winner(temp_board) == p:
                        return i
        return random.choice(empty_cells)
        
    else: # صعب جداً (Minimax لا يُهزم)
        best_score = -float('inf')
        best_move = None
        for i in empty_cells:
            temp_board = list(st.session_state.board)
            temp_board[i] = "O"
            score = minimax(temp_board, 0, False)
            if score > best_score:
                best_score = score
                best_move = i
        return best_move

# معالجة الضغط على المربعات
def handle_click(index):
    if st.session_state.board[index] == " " and not st.session_state.winner:
        st.session_state.board[index] = st.session_state.current_player
        st.session_state.winner = check_winner(st.session_state.board)
        
        if not st.session_state.winner:
            if mode == "لاعبين (2 Players)":
                st.session_state.current_player = "O" if st.session_state.current_player == "X" else "X"
            else: # نمط الكمبيوتر
                st.session_state.current_player = "O"
                comp_move = get_computer_move()
                if comp_move is not None:
                    st.session_state.board[comp_move] = "O"
                    st.session_state.winner = check_winner(st.session_state.board)
                if not st.session_state.winner:
                    st.session_state.current_player = "X"

# رسم لوحة اللعبة (3x3)
# توزيع الأزرار بشكل شبكة 3×3 متلاحمة بجانب بعضها
for row in range(3):
    row_cols = st.columns(3)
    for col in range(3):
        i = row * 3 + col
        cell_value = st.session_state.board[i]
        with row_cols[col]:
                st.button(cell_value, key=f"cell_{i}", on_click=handle_click, args=(i,))
# عرض النتيجة وحالة اللعب
if st.session_state.winner:
    if st.session_state.winner == "تعادل":
        st.markdown("<div class='status'>🤝 انتهت المباراة بالتعادل!</div>", unsafe_allow_html=True)
    else:
        st.markdown(f"<div class='status'>🎉 الفائز هو اللاعب: {st.session_state.winner}</div>", unsafe_allow_html=True)
else:
    st.markdown(f"<div class='status'>دور اللاعب الحالي: {st.session_state.current_player}</div>", unsafe_allow_html=True)

# زر إعادة اللعب
if st.button("🔄 جولة جديدة (Reset)"):
    st.session_state.board = [" "] * 9
    st.session_state.current_player = "X"
    st.session_state.winner = None
    st.rerun()
