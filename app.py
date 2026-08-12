import streamlit as st
import pandas as pd
import plotly.express as px
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

st.set_page_config(page_title='Smart Resume Analyzer', page_icon='📄', layout='wide')

st.markdown('''
<style>
.main {background-color: #0f172a;}
.stApp {background-color: #0f172a; color: white;}
h1,h2,h3,h4,h5,h6,p,label {color: white;}
</style>
''', unsafe_allow_html=True)

st.title('📄 Smart Resume Analyzer')
st.write('Upload a job description and multiple resumes to calculate AI-based match scores.')

col1, col2 = st.columns(2)

with col1:
    st.subheader('Upload Job Description')
    jd_file = st.file_uploader('Job Description (TXT)', type=['txt'])

with col2:
    st.subheader('Upload Resumes')
    resume_files = st.file_uploader('Resumes (TXT)', type=['txt'], accept_multiple_files=True)

if jd_file and resume_files:

    jd_text = jd_file.read().decode('utf-8')

    results = []

    for file in resume_files:
        resume_text = file.read().decode('utf-8')

        vectorizer = TfidfVectorizer(stop_words='english')
        vectors = vectorizer.fit_transform([resume_text, jd_text])

        score = cosine_similarity(vectors[0:1], vectors[1:2])[0][0]
        score_percent = round(score * 100, 2)

        results.append({
            'Candidate': file.name,
            'Match Score': score_percent
        })

    df = pd.DataFrame(results).sort_values(by='Match Score', ascending=False).reset_index(drop=True)

    st.success('Analysis Complete!')

    colA, colB = st.columns([1, 1])

    with colA:
        st.markdown('### 🏆 Leaderboard')
        top_candidate = df.iloc[0]
        st.metric(label='Top Candidate', value=top_candidate['Candidate'], delta=f"{top_candidate['Match Score']}% Match")
        st.dataframe(df, use_container_width=True)

    with colB:
        st.markdown('### 📊 Visual Comparison')
        fig = px.bar(
            df,
            x='Candidate',
            y='Match Score',
            text='Match Score',
            title='Resume Match Scores'
        )
        fig.update_layout(
            template='plotly_dark',
            plot_bgcolor='#0f172a',
            paper_bgcolor='#0f172a',
            font_color='white'
        )
        st.plotly_chart(fig, use_container_width=True)

    st.markdown('---')
    st.markdown('### 🎯 Match Status')

    for _, row in df.iterrows():
        score = row['Match Score']
        if score >= 85:
            status = '🟢 Excellent Match'
        elif score >= 70:
            status = '🟡 Good Match'
        else:
            status = '🔴 Needs Improvement'

        st.write(f"**{row['Candidate']}** — {score}% — {status}")

else:
    st.info('Upload one job description and at least one resume to start analysis.')