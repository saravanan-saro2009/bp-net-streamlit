"""
BP Type Classification and Lifestyle Guidance Helper for BP-Net.
Educational project, not medical advice. A doctor decides treatment.

Categories (using the higher category when systolic and diastolic differ):
- Grade 3 hypertension: 180+ or 110+
- Grade 2 hypertension: 160-179 or 100-109
- Grade 1 hypertension: 140-159 or 90-99
- High normal:          130-139 or 85-89
- Normal:               120-129 or 80-84
- Low BP:               below 90 or below 60
- Optimal:              below 120 and below 80 (90-119 and 60-79)
"""

TREATMENT_NOTE = "A doctor decides treatment."
DISCLAIMER_NOTE = "Educational project, not medical advice."
RISK_ESTIMATE_LABEL = "Model estimate (from patient details only)"

RED_FLAG_SYMPTOMS = {
    "fainting": "Fainting",
    "confusion": "Confusion",
    "chest_pain": "Chest pain",
    "cold_clammy_skin": "Cold, clammy skin",
}

HIGH_BP_EMERGENCY_TITLE = "Urgent: Measured BP is 180/110 mmHg or higher"
LOW_BP_EMERGENCY_TITLE = "Get emergency care now, call 108"

EMERGENCY_TEXT = (
    "Recheck your blood pressure after 5 minutes of quiet rest and get medical "
    "care today. If you have chest pain, breathlessness, weakness, or vision "
    "problems, go to emergency immediately (call 108)."
)

LOW_BP_EMERGENCY_TEXT = (
    "Get emergency care now, call 108. Very low blood pressure (below 70 systolic "
    "or below 40 diastolic) or symptoms such as fainting, confusion, chest pain, "
    "or cold, clammy skin can be life-threatening."
)


def classify_bp(systolic, diastolic):
    """
    Classify systolic/diastolic BP (mmHg) using the higher category rule.
    Returns a dict with key, label, color, css_class, gauge_pct, and summary.
    """
    sys_v = float(systolic)
    dia_v = float(diastolic)

    if sys_v >= 180 or dia_v >= 110:
        return {
            "key": "grade_3",
            "label": "Grade 3 hypertension",
            "color": "#991b1b",
            "bg": "#fee2e2",
            "css_class": "bp-grade-3",
            "gauge_pct": 96,
            "summary": "Severely elevated reading (180+ or 110+ mmHg). Needs prompt medical attention.",
        }
    if sys_v >= 160 or dia_v >= 100:
        return {
            "key": "grade_2",
            "label": "Grade 2 hypertension",
            "color": "#c2410c",
            "bg": "#ffedd5",
            "css_class": "bp-grade-2",
            "gauge_pct": 80,
            "summary": "Moderately to strongly elevated reading (160–179 or 100–109 mmHg).",
        }
    if sys_v >= 140 or dia_v >= 90:
        return {
            "key": "grade_1",
            "label": "Grade 1 hypertension",
            "color": "#dc2626",
            "bg": "#fee2e2",
            "css_class": "bp-grade-1",
            "gauge_pct": 66,
            "summary": "Mildly elevated hypertension range (140–159 or 90–99 mmHg).",
        }
    if sys_v >= 130 or dia_v >= 85:
        return {
            "key": "high_normal",
            "label": "High normal",
            "color": "#b45309",
            "bg": "#fef3c7",
            "css_class": "bp-high-normal",
            "gauge_pct": 52,
            "summary": "Borderline elevated reading (130–139 or 85–89 mmHg). Monitor regularly.",
        }
    if sys_v >= 120 or dia_v >= 80:
        return {
            "key": "normal",
            "label": "Normal",
            "color": "#0f766e",
            "bg": "#ccfbf1",
            "css_class": "bp-normal",
            "gauge_pct": 38,
            "summary": "Healthy normal blood pressure range (120–129 or 80–84 mmHg).",
        }
    if sys_v < 90 or dia_v < 60:
        return {
            "key": "low",
            "label": "Low BP",
            "color": "#1d4ed8",
            "bg": "#dbeafe",
            "css_class": "bp-low",
            "gauge_pct": 12,
            "summary": "Below typical resting range (below 90 or below 60 mmHg).",
        }
    return {
        "key": "optimal",
        "label": "Optimal",
        "color": "#15803d",
        "bg": "#dcfce7",
        "css_class": "bp-optimal",
        "gauge_pct": 25,
        "summary": "Optimal blood pressure range (below 120 and below 80 mmHg).",
    }


GUIDANCE_BY_KEY = {
    "low": {
        "diet": "Eat regular, balanced meals with vegetables, fruits, whole grains, and enough water to stay hydrated.",
        "salt": "Do not cut salt aggressively unless advised; follow normal balanced intake and discuss any changes with a doctor.",
        "exercise": "Choose gentle, regular activity like walking and stand up slowly from sitting or lying down.",
        "weight": "Maintain a healthy body weight suited to your height and age.",
        "sleep": "Aim for 7–8 hours of regular sleep each night.",
        "alcohol": "Avoid or limit alcohol, as it can worsen dizziness and dehydration.",
        "recheck": "Recheck your blood pressure after resting 5 minutes, especially if you feel dizzy or lightheaded.",
        "doctor": "See a doctor to check the cause of low readings, especially if they keep happening or come with fainting, dizziness, or fatigue. A doctor decides treatment.",
    },
    "optimal": {
        "diet": "Keep eating plenty of fruits, vegetables, pulses, whole grains, and low-fat dairy.",
        "salt": "Keep salt moderate (under about 5 g or 1 teaspoon per day) and limit packaged snacks.",
        "exercise": "Stay active with at least 150 minutes of brisk walking or moderate exercise per week.",
        "weight": "Maintain a healthy weight and waist size.",
        "sleep": "Keep a consistent 7–8 hour sleep schedule.",
        "alcohol": "Avoid alcohol or keep intake very limited.",
        "recheck": "Recheck once every 6–12 months during routine checkups.",
        "doctor": "Continue routine preventive visits. A doctor decides treatment if anything changes.",
    },
    "normal": {
        "diet": "Focus on home-cooked meals rich in vegetables, fruits, whole grains, and healthy proteins.",
        "salt": "Keep daily salt under 5 g (about 1 teaspoon); reduce pickles, chips, and instant foods.",
        "exercise": "Aim for 30 minutes of moderate activity (like brisk walking or cycling) on most days.",
        "weight": "Maintain a healthy BMI through steady diet and daily movement.",
        "sleep": "Target 7–8 hours of restful sleep and manage daily stress.",
        "alcohol": "Avoid or limit alcohol intake.",
        "recheck": "Recheck every 3–6 months to make sure readings stay steady.",
        "doctor": "Mention your readings during routine checkups. A doctor decides treatment.",
    },
    "high_normal": {
        "diet": "Shift toward a heart-friendly diet: more leafy greens, fruits, oats, beans, and fewer fried foods.",
        "salt": "Cut down on added table salt, sauces, papads, and processed foods (aim under 5 g/day).",
        "exercise": "Build up to 150 minutes per week of brisk walking, swimming, or light jogging.",
        "weight": "Even a modest weight reduction (if overweight) can help bring readings down.",
        "sleep": "Keep 7–8 hours of regular sleep and avoid late-night screens or heavy caffeine.",
        "alcohol": "Reduce or avoid alcohol; avoid smoking as well.",
        "recheck": "Recheck weekly for a few weeks at the same time of day after 5 minutes of rest.",
        "doctor": "Schedule a routine doctor visit to confirm with a calibrated BP monitor. A doctor decides treatment.",
    },
    "grade_1": {
        "diet": "Follow a balanced low-fat, plant-rich diet (vegetables, fruits, whole grains, nuts, pulses).",
        "salt": "Strictly limit salt (avoid extra table salt, pickles, canned soups, and salty fast food).",
        "exercise": "Do regular moderate aerobic exercise for 30 minutes most days, after clearing any concerns with a doctor.",
        "weight": "Work steadily toward a healthy BMI with portion control and daily activity.",
        "sleep": "Prioritize 7–8 hours of quality sleep and check for loud snoring or poor sleep.",
        "alcohol": "Avoid alcohol or cut back sharply.",
        "recheck": "Keep a morning and evening log for 1–2 weeks using a validated upper-arm BP monitor.",
        "doctor": "Book a doctor appointment soon to confirm readings and discuss next steps. A doctor decides treatment.",
    },
    "grade_2": {
        "diet": "Eat light, heart-healthy home-cooked meals low in saturated fat, sugar, and refined carbs.",
        "salt": "Keep salt very low; check food labels and skip salty snacks, sauces, and cured foods.",
        "exercise": "Keep activity gentle and steady (like calm walking) until your doctor clears heavier workouts.",
        "weight": "Focus on gradual, safe weight management guided by a healthcare professional.",
        "sleep": "Aim for 7–8 hours of calm sleep and practice slow breathing to reduce stress.",
        "alcohol": "Stop or strongly avoid alcohol.",
        "recheck": "Recheck after 5 minutes of quiet rest, twice daily, and write down each reading.",
        "doctor": "See a doctor promptly (within a few days) for proper evaluation. A doctor decides treatment.",
    },
    "grade_3": {
        "diet": "Focus on simple, low-salt, low-fat foods and stay calmly hydrated while awaiting medical care.",
        "salt": "Avoid added salt and high-sodium packaged or restaurant foods completely.",
        "exercise": "Avoid strenuous exercise or heavy lifting until evaluated and cleared by a doctor.",
        "weight": "Do not start crash diets; discuss long-term weight goals with your doctor after stabilization.",
        "sleep": "Rest quietly in a seated position; avoid stress and get regular sleep once evaluated.",
        "alcohol": "Do not drink alcohol.",
        "recheck": "Recheck after 5 minutes of quiet rest to confirm the reading.",
        "doctor": "Get medical care today. If you have chest pain, breathlessness, weakness, or vision problems, go to emergency immediately (call 108). A doctor decides treatment.",
    },
}


def normalize_symptoms(symptoms):
    """Return canonical list of valid red-flag symptom keys."""
    if not symptoms:
        return []
    if isinstance(symptoms, str):
        raw_items = [item.strip().lower() for item in symptoms.split(",")]
    else:
        raw_items = [str(item).strip().lower() for item in symptoms]
    seen = []
    for item in raw_items:
        if item in RED_FLAG_SYMPTOMS and item not in seen:
            seen.append(item)
    return seen


def get_bp_assessment(pred_sys, pred_dia, measured_sys=None, measured_dia=None, symptoms=None):
    """
    Determine which BP reading is used for the type & guidance.
    - If measured BP is provided, use measured BP.
    - Otherwise, use predicted BP and label as 'Estimated type, confirm with a BP monitor'.
    - Triggers emergency alert for measured BP >= 180/110, measured BP < 70 systolic or
      < 40 diastolic, or reported red-flag symptoms (fainting, confusion, chest pain,
      cold clammy skin).
    """
    has_measured = measured_sys is not None and measured_dia is not None
    if has_measured:
        ref_sys = float(measured_sys)
        ref_dia = float(measured_dia)
        source_label = "Based on your measured BP"
        is_estimated = False
    else:
        ref_sys = float(pred_sys)
        ref_dia = float(pred_dia)
        source_label = "Estimated type, confirm with a BP monitor"
        is_estimated = True

    bp_type = classify_bp(ref_sys, ref_dia)
    guidance = GUIDANCE_BY_KEY[bp_type["key"]]

    symptom_keys = normalize_symptoms(symptoms)
    symptom_labels = [RED_FLAG_SYMPTOMS[k] for k in symptom_keys]

    is_low_bp = has_measured and (ref_sys < 90 or ref_dia < 60)
    is_high_emergency = has_measured and (ref_sys >= 180 or ref_dia >= 110)
    is_low_emergency = (has_measured and (ref_sys < 70 or ref_dia < 40)) or bool(symptom_keys)
    is_emergency = is_high_emergency or is_low_emergency

    if is_low_emergency:
        emergency_title = LOW_BP_EMERGENCY_TITLE
        emergency_text = LOW_BP_EMERGENCY_TEXT
        if symptom_labels:
            emergency_text += f" Reported symptoms: {', '.join(symptom_labels)}."
        if is_high_emergency:
            emergency_text += f" {EMERGENCY_TEXT}"
    elif is_high_emergency:
        emergency_title = HIGH_BP_EMERGENCY_TITLE
        emergency_text = EMERGENCY_TEXT
    else:
        emergency_title = None
        emergency_text = None

    return {
        "used_systolic": round(ref_sys, 1),
        "used_diastolic": round(ref_dia, 1),
        "source_label": source_label,
        "is_estimated": is_estimated,
        "is_measured": has_measured,
        "is_low_bp": is_low_bp,
        "is_high_emergency": is_high_emergency,
        "is_low_emergency": is_low_emergency,
        "is_emergency": is_emergency,
        "emergency_title": emergency_title,
        "emergency_text": emergency_text,
        "symptoms": symptom_labels,
        "symptom_keys": symptom_keys,
        "risk_estimate_label": RISK_ESTIMATE_LABEL,
        "bp_type": bp_type,
        "guidance": guidance,
        "treatment_note": TREATMENT_NOTE,
    }
