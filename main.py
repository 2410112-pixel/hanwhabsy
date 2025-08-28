import random
import streamlit as st

batting_results = ['아웃', '안타', '2루타', '3루타', '홈런']
weights = [0.4, 0.3, 0.15, 0.1, 0.05]

def at_bat():
    return random.choices(batting_results, weights)[0]

def play_half_inning(team_name):
    outs = 0
    bases = [False, False, False]
    score = 0
    log = []

    log.append(f"🟢 {team_name} 공격 시작!")

    while outs < 3:
        result = at_bat()
        log.append(f"타석 결과: {result}")

        if result == '아웃':
            outs += 1
            log.append(f"아웃! 현재 아웃: {outs}")
        elif result == '안타':
            if bases[2]:
                score += 1
            bases = [True] + bases[:2]
        elif result == '2루타':
            if bases[2]: score += 1
            if bases[1]: score += 1
            bases = [False, True, bases[0]]
        elif result == '3루타':
            score += sum(bases)
            bases = [False, False, True]
        elif result == '홈런':
            score += 1 + sum(bases)
            bases = [False, False, False]
            log.append("홈런!")

        log.append(f"현재 점수: {score}, 루상: {bases}")

    log.append(f"🛑 이닝 종료! {team_name} 이닝 점수: {score}\n")
    return score, log

def play_game():
    user_total = 0
    com_total = 0
    game_log = []

    for inning in range(1, 10):
        game_log.append(f"⚾ {inning}회")
        user_score, user_log = play_half_inning("사용자")
        com_score, com_log = play_half_inning("컴퓨터")
        user_total += user_score
        com_total += com_score
        game_log.extend(user_log + com_log)
        game_log.append(f">> {inning}회 종료: 사용자 {user_total} - 컴퓨터 {com_total}\n")

    game_log.append("🏁 경기 종료!")
    if user_total > com_total:
        game_log.append(f"🎉 사용자 승리! {user_total} : {com_total}")
    elif user_total < com_total:
        game_log.append(f"💻 컴퓨터 승리! {com_total} : {user_total}")
    else:
        game_log.append(f"🤝 무승부! {user_total} : {com_total}")
    
    return game_log

# Streamlit 앱 시작
st.title("⚾ 텍스트 기반 야구 시뮬레이션")

if st.button("게임 시작"):
    log = play_game()
    for line in log:
        st.write(line)

