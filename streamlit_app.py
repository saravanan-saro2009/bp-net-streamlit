"""BP-Net Streamlit demo. Educational only; not a medical device."""
from pathlib import Path
import json
import joblib
import pandas as pd
import streamlit as st
from bp_guidance import DISCLAIMER_NOTE, RED_FLAG_SYMPTOMS, get_bp_assessment

ROOT=Path(__file__).resolve().parent
MODEL_DIR=ROOT/"models"
st.set_page_config(page_title="BP-Net | Learning Dashboard",page_icon="🩺",layout="wide")

@st.cache_resource
def load_assets():
    names=["scaler_selected.joblib","best_reg_systolic.joblib","best_reg_diastolic.joblib","best_classifier.joblib"]
    missing=[n for n in names if not (MODEL_DIR/n).is_file()]
    if missing: raise FileNotFoundError("Missing model files: "+", ".join(missing))
    return (joblib.load(MODEL_DIR/names[0]),joblib.load(MODEL_DIR/names[1]),
            joblib.load(MODEL_DIR/names[2]),joblib.load(MODEL_DIR/names[3]),
            json.loads((MODEL_DIR/"model_metadata.json").read_text(encoding="utf-8")))

def predict_bp(age_years,gender,height,weight,cholesterol,gluc,alco):
    scaler,sys_pkg,dia_pkg,clf_pkg,meta=load_assets()
    bmi=round(weight/((height/100.0)**2),2)
    row=pd.DataFrame([{"age_years":age_years,"gender":gender,"height":height,"weight":weight,
        "bmi":bmi,"cholesterol":cholesterol,"gluc":gluc,"alco":alco}])[meta["selected_features"]]
    scaled=scaler.transform(row)
    xs=scaled if sys_pkg["scaled"] else row
    xd=scaled if dia_pkg["scaled"] else row
    xc=scaled if clf_pkg["scaled"] else row
    sys_v=float(sys_pkg["model"].predict(xs)[0])
    dia_v=float(dia_pkg["model"].predict(xd)[0])
    clf=clf_pkg["model"]
    cls=int(clf.predict(xc)[0])
    prob=float(clf.predict_proba(xc)[0][1]*100) if hasattr(clf,"predict_proba") else (100.0 if cls==1 else 0.0)
    if sys_v>=140 or dia_v>=90 or prob>=60: risk="High Risk (Hypertension)"
    elif sys_v>=130 or dia_v>=85 or prob>=40: risk="Moderate Risk"
    else: risk="Normal / Low Risk"
    return {"bmi":bmi,"pred_systolic":round(sys_v,1),"pred_diastolic":round(dia_v,1),"risk_level":risk,"risk_prob":round(prob,1)}

st.markdown("""
<style>
.block-container{max-width:1180px;padding-top:2rem;padding-bottom:3rem}
.hero{padding:1.5rem 1.7rem;border:1px solid #dbe4ee;border-radius:18px;background:#f7fbff;margin-bottom:1.2rem}
.hero h1{color:#123b5d;margin:0 0 .3rem;font-size:2.2rem}
.hero p{color:#486175;margin:0}
div[data-testid="stMetric"]{background:#fff;border:1px solid #e2e8f0;border-radius:12px;padding:14px}
</style>
""",unsafe_allow_html=True)
st.markdown('<div class="hero"><h1>BP-Net</h1><p>Blood Pressure Prediction & Learning Dashboard · ML project demonstration</p></div>',unsafe_allow_html=True)
st.warning("Educational demonstration only. BP-Net is not a medical device and cannot diagnose or treat any condition. Model estimates are not measurements. Do not use them for treatment decisions or to delay professional care.")
page=st.sidebar.radio("Navigation",["New assessment","About the model","Privacy & limitations"])
st.sidebar.caption("Standalone Streamlit edition")

if page=="New assessment":
    st.subheader("Patient attributes")
    st.caption("Use synthetic or appropriately de-identified sample information. Do not enter identifiable or real patient records.")
    with st.form("assessment"):
        left,right=st.columns(2)
        with left:
            age=st.number_input("Age (years)",18,100,50)
            gender_label=st.selectbox("Gender code used by training data",["Female (1)","Male (2)"])
            height=st.number_input("Height (cm)",120.0,220.0,165.0,0.5)
            weight=st.number_input("Weight (kg)",30.0,200.0,72.0,0.5)
        with right:
            cholesterol_label=st.selectbox("Cholesterol level",["Normal","Above normal","Well above normal"])
            glucose_label=st.selectbox("Glucose level",["Normal","Above normal","Well above normal"])
            alcohol_label=st.selectbox("Alcohol consumption code",["No (0)","Yes (1)"])
            st.caption("Cholesterol/glucose levels encode as 1, 2, 3; alcohol as 0 or 1.")
        st.markdown("#### Optional measured BP (from a monitor)")
        a,b=st.columns(2)
        with a: ms_raw=st.text_input("Measured systolic (mmHg)",placeholder="Leave blank to omit")
        with b: md_raw=st.text_input("Measured diastolic (mmHg)",placeholder="Leave blank to omit")
        symptoms=st.multiselect("Warning symptoms currently present",list(RED_FLAG_SYMPTOMS.values()))
        submitted=st.form_submit_button("Run educational estimate",type="primary",use_container_width=True)
    if submitted:
        try:
            if bool(ms_raw.strip())!=bool(md_raw.strip()): raise ValueError("Enter both measured values or leave both blank.")
            ms=float(ms_raw) if ms_raw.strip() else None
            md=float(md_raw) if md_raw.strip() else None
            if ms is not None and not (50<=ms<=300 and 30<=md<=200 and md<ms and ms-md>=10):
                raise ValueError("Measured values are outside the application's input checks.")
            codes={"Normal":1,"Above normal":2,"Well above normal":3}
            alco=0 if alcohol_label=="No (0)" else 1
            symptom_keys=[key for key,label in RED_FLAG_SYMPTOMS.items() if label in symptoms]
            if symptom_keys: st.error("Selected warning symptoms may need urgent medical assessment. Do not rely on this model; seek medical help immediately.")
            with st.spinner("Loading saved models and calculating..."):
                out=predict_bp(float(age),1 if gender_label.startswith("Female") else 2,float(height),float(weight),codes[cholesterol_label],codes[glucose_label],alco)
            assessment=get_bp_assessment(out["pred_systolic"],out["pred_diastolic"],ms,md,symptoms=symptom_keys)
            st.subheader("Result overview")
            c1,c2,c3=st.columns(3)
            c1.metric("Estimated systolic",f'{out["pred_systolic"]:.1f} mmHg')
            c2.metric("Estimated diastolic",f'{out["pred_diastolic"]:.1f} mmHg')
            c3.metric("Model risk probability",f'{out["risk_prob"]:.1f}%')
            st.caption("These values are model estimates, not measurements or a diagnosis.")
            st.metric("Model risk category",out["risk_level"])
            st.metric("Calculated BMI",f'{out["bmi"]:.2f}')
            st.markdown("### BP category and guidance")
            st.info(assessment["source_label"]+(" — confirm using a validated BP monitor." if assessment["is_estimated"] else ""))
            st.write(f'**Category:** {assessment["bp_type"]["label"]} — {assessment["bp_type"]["summary"]}')
            st.write(f'**Value used for category:** {(ms if ms is not None else out["pred_systolic"]):.1f} / {(md if md is not None else out["pred_diastolic"]):.1f} mmHg')
            if assessment["is_emergency"]:
                st.error(assessment["emergency_title"] or "Urgent medical assessment")
                st.write(assessment["emergency_text"])
            with st.expander("General educational information",expanded=True):
                for title,key in [("Diet","diet"),("Salt","salt"),("Activity","exercise"),("Sleep","sleep"),("Follow-up","recheck"),("When to contact a doctor","doctor")]:
                    st.markdown(f'**{title}:** {assessment["guidance"][key]}')
            st.caption("A doctor decides treatment. Do not use this estimate to change medication or delay medical care.")
        except (ValueError,FileNotFoundError,KeyError) as exc: st.error(str(exc))
        except Exception as exc:
            st.error("The model could not complete this calculation. Check model files and package versions.")
            st.exception(exc)
elif page=="About the model":
    st.subheader("Model information")
    try:
        _,_,_,_,meta=load_assets()
        st.write("Selected features:",", ".join(meta["selected_features"]))
        st.write("Systolic model:",meta.get("best_systolic_model","Not specified"))
        st.write("Diastolic model:",meta.get("best_diastolic_model","Not specified"))
        st.write("Classifier:",meta.get("best_classifier_model","Not specified"))
        st.dataframe(pd.DataFrame(meta.get("regression_results",[])),use_container_width=True)
        st.dataframe(pd.DataFrame(meta.get("classification_results",[])),use_container_width=True)
    except Exception as exc: st.error(f"Could not load model metadata: {exc}")
    st.info("The original trained artifacts are reused without retraining. Evaluation metrics do not establish clinical performance.")
else:
    st.subheader("Privacy and limitations")
    st.markdown("""
- This demo has no account system and does not save assessment history.
- Do not enter names, phone numbers, addresses, or identifiable health information.
- Model output may be inaccurate and may not generalize to individuals.
- A prediction from patient attributes is not a blood-pressure measurement.
- Use an appropriate monitor for measured BP and consult a qualified healthcare professional.
- This app is not a medical device and must not be used for diagnosis or treatment.
""")
    st.caption(DISCLAIMER_NOTE)
