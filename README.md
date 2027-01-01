# BP-Net Streamlit

A standalone Streamlit interface for the BP-Net educational ML project. It reuses the original trained model artifacts and BP guidance logic. The original Flask repository is not modified.

> **Educational use only.** This is not a medical device or diagnostic service. Model estimates are not measured blood pressure. Do not use the app for treatment decisions or to delay professional care.

## Features
- Assessment, model information, and privacy/limitations pages.
- Reuses the original saved systolic, diastolic, and classifier model packages.
- Preserves the original selected feature order and scaling behavior.
- Displays model estimates separately from optional manually measured BP.
- No account system or persistent assessment storage in this public demo.

## Run locally
Python 3.10–3.12 recommended.

```bash
git clone https://github.com/saravanan-saro2009/bp-net-streamlit.git
cd bp-net-streamlit
python -m venv .venv
python -m pip install --upgrade pip
pip install -r requirements.txt
streamlit run streamlit_app.py
```

## Deploy on Streamlit Community Cloud
1. Open https://share.streamlit.io/ and sign in with GitHub.
2. Choose **Create app**.
3. Repository: `saravanan-saro2009/bp-net-streamlit`
4. Branch: `main`
5. Main file path: `streamlit_app.py`
6. Choose **Deploy**.

## Safety and privacy
- Use synthetic or appropriately de-identified values in demonstrations.
- Do not enter real patient information in this public demo.
- A model prediction from patient attributes is not a substitute for a validated BP monitor or professional assessment.
- Any real-world health deployment requires qualified clinical, security, privacy, and legal review.
- Only load model artifacts from a trusted source; joblib uses Python pickle serialization.

Original Flask project: https://github.com/saravanan-saro2009/bp-net
