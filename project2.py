import streamlit as st
import pandas as pd
import joblib
import plotly.express as px

# ---------------- PAGE ----------------

st.set_page_config(
    page_title="PulseFit Elite",
    page_icon="🏋️",
    layout="wide"
)

# ---------------- STYLE ----------------

st.markdown("""
<style>

.stApp{
background:linear-gradient(135deg,#020617,#0f172a,#111827);
color:white;
}

.block-container{
padding-top:1rem;
}

.title{
text-align:center;
font-size:46px;
font-weight:800;
background:linear-gradient(90deg,#38bdf8,#ec4899);
-webkit-background-clip:text;
-webkit-text-fill-color:transparent;
}

.subtitle{
text-align:center;
color:#cbd5e1;
padding-bottom:20px;
}

[data-testid="stMetric"]{
background:rgba(255,255,255,0.08);
padding:18px;
border-radius:18px;
border:1px solid rgba(255,255,255,.08);
}

.stButton>button{
width:100%;
height:55px;
border:none;
border-radius:16px;
font-size:20px;
font-weight:bold;
background:linear-gradient(90deg,#7c3aed,#ec4899);
color:white;
}

.stButton>button:hover{
transform:scale(1.02);
transition:0.3s;
}

</style>
""", unsafe_allow_html=True)

# ---------------- MODEL ----------------

try:
    model=joblib.load("linear_model.pkl")
except Exception as e:
    st.error(e)
    st.stop()

# ---------------- HEADER ----------------

st.markdown(
"<div class='title'>PulseFit Elite</div>",
unsafe_allow_html=True
)

st.markdown(
"<div class='subtitle'>Personal workout analytics dashboard</div>",
unsafe_allow_html=True
)

# ---------------- SIDEBAR ----------------

st.sidebar.title("Profile")

age=st.sidebar.slider(
"Age",18,70,25)

weight=st.sidebar.slider(
"Weight (kg)",
40.0,120.0,65.0)

height=st.sidebar.slider(
"Height (m)",
1.4,2.2,1.75)

max_bpm=st.sidebar.slider(
"Max BPM",
100,220,180)

avg_bpm=st.sidebar.slider(
"Average BPM",
50,200,120)

rest_bpm=st.sidebar.slider(
"Rest BPM",
40,100,60)

# ---------------- CALCULATIONS ----------------

bmi=weight/(height**2)

score=100-(abs(22-bmi)*3)

score=max(0,min(100,int(score)))

if bmi<18.5:
    status="Underweight"

elif bmi<25:
    status="Healthy"

elif bmi<30:
    status="Overweight"

else:
    status="High"

# ---------------- TOP CARDS ----------------

c1,c2,c3,c4=st.columns(4)

c1.metric("BMI",round(bmi,2))
c2.metric("Health",status)
c3.metric("Fitness Score",f"{score}/100")
c4.metric("Max BPM",max_bpm)

st.write("")

# ---------------- CHARTS ----------------

left,right=st.columns(2)

with left:

    data=pd.DataFrame({
    "Type":["Max","Average","Rest"],
    "BPM":[max_bpm,avg_bpm,rest_bpm]
    })

    fig=px.bar(
    data,
    x="Type",
    y="BPM",
    title="Heart Performance"
    )

    st.plotly_chart(
    fig,
    use_container_width=True
    )

with right:

    donut=px.pie(
    names=["Fitness","Remaining"],
    values=[score,100-score],
    hole=.72
    )

    donut.update_layout(
    title="Fitness Meter"
    )

    st.plotly_chart(
    donut,
    use_container_width=True
    )

# ---------------- PREDICT ----------------

st.write("")

if st.button("View Results"):

    values=[
        age,
        weight,
        height,
        max_bpm,
        avg_bpm,
        rest_bpm
    ]

    total=model.n_features_in_

    while len(values)<total:
        values.append(0)

    X=pd.DataFrame([values])

    prediction=model.predict(X)

    st.success(
    f"Result: {round(prediction[0],2)}"
    )

    st.progress(score)

    st.balloons()