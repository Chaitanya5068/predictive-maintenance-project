# 🚀 AI Predictive Maintenance (FIXED VERSION)

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report
from io import BytesIO

# PDF
try:
    from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image
    from reportlab.lib.styles import getSampleStyleSheet
    import matplotlib.pyplot as plt
    PDF_AVAILABLE = True
except:
    PDF_AVAILABLE = False

# ---------------- CONFIG ----------------
st.set_page_config(page_title="AI Predictive Maintenance", layout="wide")

# ---------------- STYLE ----------------
st.markdown("""
<style>
body {background-color:#0f172a;}

.card {
    background: rgba(255,255,255,0.05);
    padding:15px;
    border-radius:10px;
}

/* FULL WIDTH FOOTER */
.footer {
    position: fixed;
    bottom: 0;
    left: 0;
    right: 0;
    width: 100vw;
    text-align: center;
    padding: 10px;
    background-color: #0f172a;
    color: white;
    border-top: 1px solid #1e293b;
    z-index: 999;
}
</style>
""", unsafe_allow_html=True)

# ---------------- NAVBAR ----------------
tabs = ["📊 Dashboard", "⚙️ Train", "🔮 Predict", "📁 History & Reports"]

if "active_tab" not in st.session_state:
    st.session_state.active_tab = tabs[0]

cols = st.columns(len(tabs))
for i, tab in enumerate(tabs):
    if cols[i].button(tab, use_container_width=True):
        st.session_state.active_tab = tab

st.markdown("---")

# ---------------- FILE UPLOAD ----------------
st.sidebar.markdown("### 📁 Upload Dataset")
uploaded_file = st.sidebar.file_uploader("", type=["csv","xlsx","xls","txt"])

@st.cache_data
def load_file(file):
    if file.name.endswith(".csv"):
        return pd.read_csv(file)
    elif file.name.endswith((".xlsx",".xls")):
        return pd.read_excel(file)
    else:
        return pd.read_csv(file, sep=None, engine='python')

# ---------------- PDF FUNCTION ----------------
def generate_pdf(df, text):
    buffer = BytesIO()
    doc = SimpleDocTemplate(buffer)
    styles = getSampleStyleSheet()

    elements = []
    elements.append(Paragraph("AI Predictive Maintenance Report 🚀", styles['Title']))
    elements.append(Spacer(1, 12))

    for line in text.split("\n"):
        elements.append(Paragraph(line, styles['Normal']))
        elements.append(Spacer(1, 8))

    if "Machine failure" in df:
        fig, ax = plt.subplots()
        df["Machine failure"].value_counts().plot(kind="bar", ax=ax)
        ax.set_title("Failure Distribution")

        img_buffer = BytesIO()
        plt.savefig(img_buffer, format="png")
        img_buffer.seek(0)
        plt.close()

        elements.append(Spacer(1, 12))
        elements.append(Image(img_buffer, width=400, height=250))

    doc.build(elements)
    buffer.seek(0)
    return buffer

# ---------------- HERO ----------------
if not uploaded_file:
    st.markdown("""
    <h2 style='text-align:center;color:#22c55e;'>AI Predictive Maintenance</h2>
    <p style='text-align:center;color:gray;'>Upload dataset to begin analysis</p>
    """, unsafe_allow_html=True)
    st.stop()

# ---------------- LOAD DATA ----------------
df = load_file(uploaded_file)
st.success("Dataset loaded successfully")

# ---------------- DASHBOARD ----------------
if st.session_state.active_tab == "📊 Dashboard":

    col1, col2, col3 = st.columns(3)
    col1.metric("Rows", df.shape[0])
    col2.metric("Columns", df.shape[1])
    col3.metric("Failures", int(df["Machine failure"].sum()) if "Machine failure" in df else 0)

    st.markdown("<div class='card'>", unsafe_allow_html=True)
    st.dataframe(df.head(), use_container_width=True)
    st.markdown("</div>", unsafe_allow_html=True)

    if "Machine failure" in df:
        fig = px.pie(df, names="Machine failure", hole=0.4)
        st.plotly_chart(fig, use_container_width=True)

# ---------------- TRAIN ----------------
elif st.session_state.active_tab == "⚙️ Train":

    if "Machine failure" in df:
        if st.button("Train Model"):
            X = df.drop(columns=["Machine failure"]).select_dtypes(include=[np.number])
            y = df["Machine failure"]

            scaler = StandardScaler()
            X_scaled = scaler.fit_transform(X)

            X_train,X_test,y_train,y_test = train_test_split(X_scaled,y,test_size=0.2)

            model = LogisticRegression(max_iter=1000)
            model.fit(X_train,y_train)

            st.session_state.model = model
            st.session_state.scaler = scaler

            st.success("Model trained")
            st.code(classification_report(y_test,model.predict(X_test)))

# ---------------- PREDICT ----------------
elif st.session_state.active_tab == "🔮 Predict":

    if "model" not in st.session_state:
        st.warning("Train model first")
    else:
        input_data = {}
        cols = st.columns(3)

        for i,col in enumerate(df.select_dtypes(include=[np.number]).columns):
            if col != "Machine failure":
                input_data[col] = cols[i%3].number_input(col, value=float(df[col].mean()))

        if st.button("Predict"):
            inp = pd.DataFrame([input_data])
            scaled = st.session_state.scaler.transform(inp)
            prob = st.session_state.model.predict_proba(scaled)[0][1]

            st.metric("Confidence", f"{prob:.2%}")
            st.progress(prob)

            if prob > 0.5:
                st.error("Failure risk")
            else:
                st.success("Healthy")

# ---------------- REPORT ----------------
elif st.session_state.active_tab == "📁 History & Reports":

    total = df.shape[0]
    fail = int(df["Machine failure"].sum()) if "Machine failure" in df else 0
    rate = (fail/total)*100 if total>0 else 0

    report = f"""
Total Records: {total}
Failures: {fail}
Failure Rate: {rate:.2f}%
"""

    st.markdown("<div class='card'>", unsafe_allow_html=True)
    st.text(report)
    st.markdown("</div>", unsafe_allow_html=True)

    # ✅ FIXED GRAPH
    if "Machine failure" in df:
        st.subheader("📊 Failure Distribution")

        counts = df["Machine failure"].value_counts().reset_index()
        counts.columns = ["Failure", "Count"]

        fig = px.bar(
            counts,
            x="Failure",
            y="Count",
            color="Failure"
        )

        st.plotly_chart(fig, use_container_width=True)

    # PDF download
    if PDF_AVAILABLE:
        pdf = generate_pdf(df, report)
        st.download_button("📄 Download PDF Report", pdf, "report.pdf", mime="application/pdf")
    else:
        st.warning("Install reportlab for PDF support")

# ---------------- FOOTER ----------------
st.markdown("""
<div class="footer">
AI Predictive Maintenance Platform 🚀 | © Chaitanya 
</div>
""", unsafe_allow_html=True)