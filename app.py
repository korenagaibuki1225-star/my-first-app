import streamlit as st
import pandas as pd
import plotly.graph_objects as go

# ページの設定
st.set_page_config(page_title="ビッグファイブ適性診断", layout="wide")

st.title("🧠 心理学・ビッグファイブによる『理想の労働環境』診断")
st.write("現代心理学で最も有力な『特性5因子モデル』に基づき、あなたの適性を索敵します。")

st.markdown("---")

# --- 質問セクション ---
st.subheader("【診断】あなたの性格・行動指針に最も近い数値を選んでください")

col1, col2 = st.columns(2)

with col1:
    st.write("### 🟦 開放性 (Openness)")
    q1 = st.slider("1. 新しいアイデアや独創的な解決策を考えるのが好きだ", 0, 100, 50)
    q2 = st.slider("2. 変化の少ない安定した仕事より、変化の激しい仕事を好む", 0, 100, 50)

    st.write("### 🟩 誠実性 (Conscientiousness)")
    q3 = st.slider("3. 物事をきっちり計画し、期限を守ることに自信がある", 0, 100, 50)
    q4 = st.slider("4. 細かなミスも許さず、粘り強く仕事に取り組める", 0, 100, 50)

    st.write("### 🟨 外向性 (Extraversion)")
    q5 = st.slider("5. 初対面の人と話したり、注目される場にいても疲れない", 0, 100, 50)
    q6 = st.slider("6. チームの先頭に立って、周囲を巻き込むのが得意だ", 0, 100, 50)

with col2:
    st.write("### 🟧 協調性 (Agreeableness)")
    q7 = st.slider("7. 他人の感情に敏感で、チームの和を乱さないよう配慮する", 0, 100, 50)
    q8 = st.slider("8. 競争で勝つことより、誰かのサポートをすることに喜びを感じる", 0, 100, 50)

    st.write("### 🟥 情緒安定性 (Emotional Stability)")
    q9 = st.slider("9. 予期せぬトラブルやプレッシャーがあっても冷静でいられる", 0, 100, 50)
    q10 = st.slider("10. 失敗しても落ち込みすぎず、すぐに切り替えられる", 0, 100, 50)

# スコアの計算
score_op = (q1 + q2) / 2
score_co = (q3 + q4) / 2
score_ex = (q5 + q6) / 2
score_ag = (q7 + q8) / 2
score_es = (q9 + q10) / 2

st.markdown("---")

# --- 診断実行 ---
if st.button("🔥 診断結果を解析せよ！"):
    
    categories = ['開放性', '誠実性', '外向性', '協調性', '情緒安定性']
    scores = [score_op, score_co, score_ex, score_ag, score_es]

    # ！！！ここが真っ直ぐにする最終奥義！！！
    # グラフの線を「最後から最初」にピシッと繋ぐために、データを1個ループさせるんや
    categories_plot = categories + [categories[0]]
    scores_plot = scores + [scores[0]]

    fig = go.Figure()

    fig.add_trace(go.Scatterpolar(
        r=scores_plot,
        theta=categories_plot,
        fill='toself',
        name='あなたの特性',
        line_color='cyan'
    ))

    fig.update_layout(
        polar=dict(
            radialaxis=dict(visible=True, range=[0, 100]),
            # 角度を90度（真上）にして、順番を固定する！
            angularaxis=dict(rotation=90, direction="clockwise", categoryarray=categories) 
        ),
        showlegend=False,
        title="あなたの特性レーダーチャート"
    )

    c1, c2 = st.columns([1, 1])
    
    with c1:
        st.plotly_chart(fig, use_container_width=True)

    with c2:
        st.subheader("🧐 診断結果の考察")
        if score_op > 70 and score_es > 60:
            st.success("【革新的な開拓者タイプ】")
            st.write("新しい技術や環境への適応力が高く、変化の激しいベンチャーやクリエイティブな職種で真価を発揮します。")
        elif score_co > 70 and score_ag > 60:
            st.success("【信頼される組織の要タイプ】")
            st.write("高い実行力と協調性を兼ね備え、大企業のプロジェクト管理やチーム運営に不可欠な存在です。")
        elif score_ex > 70:
            st.success("【影響力のあるリーダー候補】")
            st.write("対人スキルを活かした営業、コンサル、広報など、外部と交渉する場での活躍が期待できます。")
        else:
            st.success("【堅実なバランスワーカー】")
            st.write("状況に応じて自分を調整できる柔軟なタイプ。明確な役割分担がある環境で安定して力を発揮します。")