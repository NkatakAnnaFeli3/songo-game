import mysql.connector
import streamlit as st

st.title("🎴 Jeu de Songo")
st.write("Bienvenue dans votre application de Songo !")

# Test de connexion à la base de données XAMPP
try:
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="",         
        database="projet-songo"
    )
    if conn.is_connected():
        st.success("Connexion réussie à MySQL ! Les tables 'joueurs' et 'parties' sont prêtes.")
except Exception as e:
    st.error(f"Erreur de connexion : {e}")
    import streamlit as st
from logic import distribuer

if 'board' not in st.session_state:
    st.session_state.board = [5]*14

# Affichage du plateau
cols = st.columns(7)
for i, col in enumerate(cols):
    if col.button(f"Case {i+1}", key=f"btn_{i}"):
        st.session_state.board = distribuer(st.session_state.board, i)
        st.rerun() # Rafraîchit l'interface
        import streamlit as st

st.title("Jeu de Songo")

# Initialisation du plateau (14 cases, 4 graines par case)
if 'board' not in st.session_state:
    st.session_state.board = [4] * 14

def jouer(index):
    seeds = st.session_state.board[index]
    st.session_state.board[index] = 0
    current = index
    
    # Logique de distribution
    while seeds > 0:
        current = (current + 1) % 14
        st.session_state.board[current] += 1
        seeds -= 1

# Affichage du plateau en deux rangées
col_indices = range(14)
cols = st.columns(7)

# Affichage ligne 1 (Joueur 1)
for i in range(7):
    if cols[i].button(f"{st.session_state.board[i]}", key=f"btn_{i}"):
        jouer(i)
        st.rerun()

# Affichage ligne 2 (Joueur 2)
cols2 = st.columns(7)
for i in range(7, 14):
    if cols2[i-7].button(f"{st.session_state.board[i]}", key=f"btn_{i}"):
        jouer(i)
        st.rerun()
        def jouer(index, session):
    # 1. Vérifier si le joueur joue dans son camp (simple logique de tour)
    # Joueur 0 joue sur [0-6], Joueur 1 sur [7-13]
    if (session.tour == 0 and index > 6) or (session.tour == 1 and index < 7):
        return "Ce n'est pas votre camp !"

    seeds = session.board[index]
    session.board[index] = 0
    current = index
    
    # 2. Distribution
    while seeds > 0:
        current = (current + 1) % 14
        session.board[current] += 1
        seeds -= 1
        
    # 3. Logique de capture (simplifiée)
    # Si on tombe dans le camp adverse et qu'il y a 2 ou 3 graines
    if (session.tour == 0 and 7 <= current <= 13) or (session.tour == 1 and 0 <= current <= 6):
        while 2 <= session.board[current] <= 3:
            session.scores[session.tour] += session.board[current]
            session.board[current] = 0
            current -= 1 # On remonte pour voir si on peut capturer les précédentes
            if current < 0: break
            
    # 4. Inverser le tour
    session.tour = 1 - session.tour
    import streamlit as st

# Initialisation des états
if 'board' not in st.session_state:
    st.session_state.board = [4] * 14
    st.session_state.scores = [0, 0]
    st.session_state.tour = 0

# Design CSS (Apparence bois)
st.markdown("""
    <style>
    .stButton>button { width: 100%; height: 60px; font-size: 20px; border-radius: 10px; background-color: #d2b48c; }
    .score-board { font-size: 24px; font-weight: bold; text-align: center; padding: 10px; }
    </style>
""", unsafe_allow_html=True)

# Affichage des scores
st.markdown(f"<div class='score-board'>Score Joueur 0 : {st.session_state.scores[0]} | Score Joueur 1 : {st.session_state.scores[1]}</div>", unsafe_allow_html=True)
st.subheader(f"Tour du joueur : {st.session_state.tour}")

# Grille de jeu
for row in range(2):
    cols = st.columns(7)
    offset = row * 7
    for i in range(7):
        idx = offset + i
        if cols[i].button(f"{st.session_state.board[idx]}", key=f"btn_{idx}"):
            jouer(idx, st.session_state)
            st.rerun()
            import random

def ia_joue(session):
    # L'IA est le joueur 1 (indices 7 à 13)
    possibles = [i for i in range(7, 14) if session.board[i] > 0]
    
    if possibles:
        choix = random.choice(possibles)
        jouer(choix, session)
    # Dans ton fichier app.py, après avoir cliqué sur un bouton du Joueur 0 :
if cols[i].button(f"{st.session_state.board[idx]}", key=f"btn_{idx}"):
    message = jouer(idx, st.session_state)
    if message != "Ce n'est pas votre camp !":
        # Tour de l'IA après un court délai pour faire "réel"
        import time
        time.sleep(0.5) 
        ia_joue(st.session_state)
    st.rerun()
    import copy

def calculer_score_coup(board, index, joueur_ia):
    # Créer une copie virtuelle du plateau pour simuler le coup
    plateau_virtuel = list(board)
    score_virtuel = 0
    
    # 1. Simuler la distribution
    seeds = plateau_virtuel[index]
    plateau_virtuel[index] = 0
    current = index
    while seeds > 0:
        current = (current + 1) % 14
        plateau_virtuel[current] += 1
        seeds -= 1
    
    # 2. Vérifier si ce coup permet de capturer (la règle du Songo)
    # Si la dernière case contient 2 ou 3 graines dans le camp adverse
    if (joueur_ia == 1 and 0 <= current <= 6):
        while 2 <= plateau_virtuel[current] <= 3:
            score_virtuel += plateau_virtuel[current]
            plateau_virtuel[current] = 0
            current -= 1
            if current < 0: break
            
    return score_virtuel

def ia_joue(session):
    # Liste des coups possibles pour l'IA (indices 7-13)
    coups_possibles = [i for i in range(7, 14) if session.board[i] > 0]
    
    if not coups_possibles:
        return
    
    # Évaluer chaque coup
    meilleur_coup = coups_possibles[0]
    meilleur_score = -1
    
    for coup in coups_possibles:
        score = calculer_score_coup(session.board, coup, 1)
        if score > meilleur_score:
            meilleur_score = score
            meilleur_coup = coup
            
    # Jouer le meilleur coup trouvé
    jouer(meilleur_coup, session)
    def minimax(board, profondeur, est_max):
    # Condition d'arrêt : fin de la profondeur ou plateau vide
    if profondeur == 0 or sum(board) == 0:
        return evaluer_plateau(board)

    if est_max:
        meilleur_score = -float('inf')
        for coup in coups_possibles_ia(board):
            score = minimax(simuler_coup(board, coup), profondeur - 1, False)
            meilleur_score = max(meilleur_score, score)
        return meilleur_score
    else:
        meilleur_score = float('inf')
        for coup in coups_possibles_joueur(board):
            score = minimax(simuler_coup(board, coup), profondeur - 1, True)
            meilleur_score = min(meilleur_score, score)
        return meilleur_score
    import streamlit as st
import copy
import time

# --- LOGIQUE DE JEU ---
def simuler_coup(board, index):
    b = list(board)
    seeds = b[index]
    b[index] = 0
    curr = index
    while seeds > 0:
        curr = (curr + 1) % 14
        b[curr] += 1
        seeds -= 1
    return b, curr

def evaluer(board, scores):
    return scores[1] - scores[0] # Score IA - Score Joueur

def minimax(board, scores, depth, is_max):
    if depth == 0:
        return evaluer(board, scores)
    
    if is_max:
        best = -float('inf')
        for i in range(7, 14):
            if board[i] > 0:
                b_new, curr = simuler_coup(board, i)
                val = minimax(b_new, scores, depth-1, False)
                best = max(best, val)
        return best
    else:
        best = float('inf')
        for i in range(0, 7):
            if board[i] > 0:
                b_new, curr = simuler_coup(board, i)
                val = minimax(b_new, scores, depth-1, True)
                best = min(best, val)
        return best

# --- INTERFACE ET ÉTAT ---
if 'board' not in st.session_state:
    st.session_state.board = [4] * 14
    st.session_state.scores = [0, 0]

st.title("Songo vs IA (Minimax)")

# Grille de jeu
cols = st.columns(7)
for i in range(7):
    if cols[i].button(f"{st.session_state.board[i]}", key=f"p{i}"):
        # Logique de clic joueur ici
        st.session_state.board, _ = simuler_coup(st.session_state.board, i)
        
        # Tour IA avec réflexion
        with st.spinner("L'IA réfléchit..."):
            time.sleep(0.7)
            # IA choisit le coup selon Minimax
            best_move = -1
            best_val = -float('inf')
            for m in range(7, 14):
                if st.session_state.board[m] > 0:
                    b_next, _ = simuler_coup(st.session_state.board, m)
                    val = minimax(b_next, st.session_state.scores, 3, False)
                    if val > best_val:
                        best_val = val
                        best_move = m
            st.session_state.board, _ = simuler_coup(st.session_state.board, best_move)
        st.rerun()

st.write(f"Score IA : {st.session_state.scores[1]} | Joueur : {st.session_state.scores[0]}")
