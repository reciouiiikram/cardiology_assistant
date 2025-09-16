import streamlit as st
# Add Custom CSS
def add_custom_css():
    st.markdown("""
    <style>
        body { background-color: #EAF2F8; color: #333; font-family: 'Arial', sans-serif; }
        .stButton > button {
            background-color: #2374AB; color: white; border: none;
            padding: 10px 20px; border-radius: 10px; font-size: 16px;
            transition: all 0.3s ease;
        }
        .stButton > button:hover { background-color: #195A85; transform: scale(1.05); }
        .main-title { text-align: center; font-size: 40px; font-weight: bold; color: #2374AB; }
        .cardiology-header { background-color: #2374AB; padding: 20px; border-radius: 8px; }
        .cardiology-header h1 { color: white; text-align: center; }
    </style>
    """, unsafe_allow_html=True)

add_custom_css()

# Header
st.markdown('<div class="cardiology-header"><h1> ❤️Cardiology Assistant❤️</h1></div>', unsafe_allow_html=True)
st.markdown('<p class="main-title">Helping Doctors Make Better Decisions 🚑</p>', unsafe_allow_html=True)

st.sidebar.header("By RECIOUI Ikram")
st.sidebar.title("📖 How to Use This App")
st.sidebar.write("""
1. **🔍 Select a Symptom:** Choose the patient's symptom.
2. **🩺 View Diagnosis:** The app suggests a potential diagnosis.
3. **💊 Choose Treatments:** Select treatments for the patient.
4. **⚠️ Check Interactions:** Review dangerous drug interactions.
""")

# Symptoms & Diagnosis
symptoms_to_diagnosis = {
    "Chest pain": "Angina",
    "Chest tightness": "Myocardial infarction",
    "Shortness of breath": "Heart failure",
    "Fatigue": "Anemia",
    "Irregular heartbeat": "Arrhythmia",
    "Dizziness": "Hypotension",
    "Palpitations": "Atrial Fibrillation",
    "Edema": "Heart failure",
    "Rapid heart rate": "Tachycardia",
    "Slow heart rate": "Bradycardia",
    "Swollen legs": "Right-sided heart failure / Venous insufficiency",
    "Cough": "Left-sided heart failure",
    "Fever": "Infective endocarditis",
    "Bluish skin": "Cyanotic heart disease",
    "Cold extremities": "Shock",
    "Sweating": "Acute myocardial infarction",
    "Fainting": "Ventricular arrhythmia",
    "Weak pulse": "Severe aortic stenosis",
    "Fatigue and dizziness": "Cardiomyopathy",
    "Breathing difficulty": "Pulmonary embolism",
}

# Diagnosis & Treatments (Updated Version)
diagnosis_to_treatments = {
    "Angina": [
        "Aspirin", "Nitroglycerin", "Beta-blockers", "Calcium channel blockers", "Ranolazine",
        "Statins", "ACE inhibitors",
        "Lifestyle modifications (diet, smoking cessation, exercise)",
        "PCI (angioplasty with stenting)", "CABG (coronary artery bypass grafting)"
    ],
    "Heart failure": [
        "ACE inhibitors", "ARBs", "ARNI (Sacubitril/valsartan)", "Beta-blockers", "Diuretics",
        "Aldosterone antagonists", "Digoxin", "Hydralazine with nitrates",
        "SGLT2 inhibitors",
        "ICD (Implantable Cardioverter-Defibrillator)", "CRT (Cardiac Resynchronization Therapy)",
        "Lifestyle modifications (low sodium diet, fluid restriction, exercise)"
    ],
    "Anemia": [
        "Iron supplements", "IV Iron (if needed)", "Vitamin B12", "Folic acid",
        "Erythropoietin", "Blood transfusion (if severe)",
        "Dietary modification", "Treatment of underlying cause"
    ],
    "Arrhythmia": [
        "Beta-blockers", "Amiodarone", "Flecainide", "Sotalol", "Calcium channel blockers",
        "Pacemaker", "Ablation therapy", "Anticoagulants (if stroke risk)"
    ],
    "Atrial Fibrillation": [
        "Anticoagulants (Warfarin, DOACs)", "Beta-blockers", "Calcium channel blockers",
        "Amiodarone", "Electrical cardioversion", "Ablation",
        "Rate control or rhythm control strategies"
    ],
    "Tachycardia": [
        "Beta-blockers", "Calcium channel blockers", "Ablation therapy",
        "Vagal maneuvers", "Adenosine"
    ],
    "Bradycardia": [
        "Atropine", "Pacemaker", "Dopamine (for symptomatic cases)",
        "Stop AV-nodal blocking drugs (e.g., beta-blockers, CCBs)"
    ],
    "Hypotension": [
        "Fludrocortisone", "Midodrine", "Increased salt intake", "IV fluids",
        "Vasopressors (in ICU)", "Compression stockings", "Discontinue causative medications"
    ],
    "Peripheral artery disease": [
        "Antiplatelet therapy (aspirin, clopidogrel)", "Statins", "Exercise therapy",
        "Cilostazol", "Angioplasty or bypass (if severe)",
        "Smoking cessation", "Foot care (especially in diabetics)"
    ],
    "Infective endocarditis": [
        "Empiric IV antibiotics (Vancomycin + Ceftriaxone)", "Tailored antibiotics",
        "Surgery (valve replacement if needed)", "Echocardiographic monitoring",
        "Prophylactic antibiotics before dental procedures (in high-risk patients)"
    ],
    "Cyanotic heart disease": [
        "Surgical repair", "Prostaglandin E1 (to keep ductus open)", "Oxygen therapy",
        "Management of complications", "Long-term follow-up in congenital heart clinic"
    ],
    "Shock": [
        "Fluid resuscitation", "Vasopressors (Norepinephrine, Dopamine)", "Inotropes (Dobutamine)",
        "Antibiotics (if septic)", "Steroids (in adrenal crisis)", "Blood transfusion (if hemorrhagic)",
        "Treat underlying cause", "Classify shock type (septic, cardiogenic, etc.)"
    ],
    "Acute myocardial infarction": [
        "Aspirin", "Clopidogrel", "Thrombolytics", "Beta-blockers", "Statins", "ACE inhibitors",
        "PCI (angioplasty with stenting)", "CABG (in selected cases)", "Heparin",
        "Oxygen", "Morphine (for pain)", "Timely reperfusion (door-to-balloon time)"
    ],
    "Ventricular arrhythmia": [
        "Amiodarone", "Lidocaine", "ICD", "Beta-blockers", "Magnesium (if torsades de pointes)"
    ],
    "Severe aortic stenosis": [
        "Valve replacement (TAVI or surgical)", "Balloon valvuloplasty",
        "Medical management (temporary bridge)"
    ],
    "Cardiomyopathy": [
        "Beta-blockers", "ACE inhibitors", "Diuretics", "Aldosterone antagonists", "ICD",
        "Heart transplant (end-stage)", "Genetic counseling/testing", "Alcohol abstinence"
    ],
    "Pulmonary embolism": [
        "Anticoagulants (Heparin, DOACs)", "Thrombolytics", "Inferior vena cava filter",
        "Oxygen therapy", "Embolectomy (rare/severe)",
        "Risk stratification", "Long-term anticoagulation", "Compression stockings"
    ]
}


# Treatment Details (FULL DETAILS NOW)
treatment_details = {
    "Aspirin": {
        "Dosage": "75–325 mg daily",
        "Pediatric Dose": "Avoid (risk of Reye’s syndrome)",
        "Contraindications": "Active bleeding, peptic ulcer, hypersensitivity to NSAIDs"
    },
    "Nitroglycerin": {
        "Dosage": "0.3–0.6 mg sublingual every 5 minutes as needed (max 3 doses in 15 minutes)",
        "Pediatric Dose": "Not established; specialist use only",
        "Contraindications": "Severe hypotension, use of PDE5 inhibitors (sildenafil, tadalafil), increased intracranial pressure"
    },
    "Beta-blockers": {
        "Dosage": "Metoprolol 25–100 mg twice daily (varies by agent)",
        "Pediatric Dose": "1–2 mg/kg/day divided doses (specialist dosing)",
        "Contraindications": "Bradycardia, AV block, severe asthma, acute heart failure"
    },
    "Calcium channel blockers": {
        "Dosage": "Amlodipine 5–10 mg daily / Verapamil 80–120 mg TDS",
        "Pediatric Dose": "Amlodipine: 0.05–0.3 mg/kg/day",
        "Contraindications": "Severe hypotension, advanced heart block, acute MI with LV dysfunction"
    },
    "Ranolazine": {
        "Dosage": "500–1000 mg twice daily",
        "Pediatric Dose": "Not established",
        "Contraindications": "Hepatic impairment, strong CYP3A inhibitors, QT prolongation"
    },
    "Statins": {
        "Dosage": "Atorvastatin 10–80 mg daily",
        "Pediatric Dose": "10–20 mg daily (≥10 years)",
        "Contraindications": "Active liver disease, pregnancy, breastfeeding"
    },
    "ACE inhibitors": {
        "Dosage": "Enalapril 2.5–20 mg twice daily",
        "Pediatric Dose": "0.1–0.5 mg/kg/day divided doses",
        "Contraindications": "History of angioedema, bilateral renal artery stenosis, pregnancy"
    },
    "Lifestyle modifications": {
        "Dosage": "N/A",
        "Pediatric Dose": "N/A",
        "Contraindications": "None"
    },
    "PCI (angioplasty with stenting)": {
        "Dosage": "Procedure-based",
        "Pediatric Dose": "Used in congenital/adolescent cases by specialists",
        "Contraindications": "Uncontrolled bleeding, severe comorbidities precluding surgery"
    },
    "CABG (coronary artery bypass grafting)": {
        "Dosage": "Surgical procedure",
        "Pediatric Dose": "Performed in congenital heart disease cases",
        "Contraindications": "Severe comorbidities, lack of suitable graft vessels"
    },
    "ARBs": {
        "Dosage": "Losartan 25–100 mg daily",
        "Pediatric Dose": "0.7 mg/kg/day",
        "Contraindications": "Pregnancy, bilateral renal artery stenosis, angioedema"
    },
    "ARNI (Sacubitril/valsartan)": {
        "Dosage": "50–200 mg twice daily",
        "Pediatric Dose": "Not established",
        "Contraindications": "Concurrent ACE inhibitor use, history of angioedema, pregnancy"
    },
    "Diuretics": {
        "Dosage": "Furosemide 20–80 mg daily (oral/IV as needed)",
        "Pediatric Dose": "1–2 mg/kg/dose every 6–12h",
        "Contraindications": "Severe dehydration, anuria, electrolyte imbalance"
    },
    "Aldosterone antagonists": {
        "Dosage": "Spironolactone 25–50 mg daily",
        "Pediatric Dose": "1–3 mg/kg/day divided doses",
        "Contraindications": "Hyperkalemia, Addison’s disease, renal failure"
    },
    "Digoxin": {
        "Dosage": "0.125–0.25 mg daily",
        "Pediatric Dose": "Loading: 10–15 mcg/kg; Maintenance: 5–10 mcg/kg/day",
        "Contraindications": "Ventricular fibrillation, heart block, hypokalemia"
    },
    "Hydralazine with nitrates": {
        "Dosage": "Hydralazine 25–75 mg TDS + Isosorbide dinitrate 20–40 mg TDS",
        "Pediatric Dose": "Not standard, specialist use",
        "Contraindications": "Severe hypotension, lupus-like syndrome, PDE5 inhibitor use"
    },
    "SGLT2 inhibitors": {
        "Dosage": "Dapagliflozin 10 mg daily, Empagliflozin 10–25 mg daily",
        "Pediatric Dose": "Not established",
        "Contraindications": "Type 1 diabetes, DKA, severe renal impairment"
    },
    "ICD (Implantable Cardioverter-Defibrillator)": {
        "Dosage": "Device-based therapy",
        "Pediatric Dose": "Specialist use in pediatrics",
        "Contraindications": "Severe infection, inability to undergo surgery"
    },
    "CRT (Cardiac Resynchronization Therapy)": {
        "Dosage": "Device implantation",
        "Pediatric Dose": "Specialist use in pediatric cardiomyopathy",
        "Contraindications": "Sepsis, surgical contraindications"
    },
    "Iron supplements": {
        "Dosage": "Ferrous sulfate 100–200 mg elemental iron/day",
        "Pediatric Dose": "3–6 mg/kg/day elemental iron",
        "Contraindications": "Hemochromatosis, hemosiderosis"
    },
    "IV Iron": {
        "Dosage": "Iron sucrose 200 mg IV every 1–2 weeks",
        "Pediatric Dose": "1–2 mg/kg/dose IV (specialist use)",
        "Contraindications": "Active infection, iron overload"
    },
    "Vitamin B12": {
        "Dosage": "Cyanocobalamin 1000 mcg IM monthly",
        "Pediatric Dose": "30–50 mcg/day oral (deficiency states)",
        "Contraindications": "Leber’s optic neuropathy"
    },
    "Folic acid": {
        "Dosage": "1–5 mg daily",
        "Pediatric Dose": "0.1–0.4 mg daily",
        "Contraindications": "Untreated B12 deficiency (may mask symptoms)"
    },
    "Erythropoietin": {
        "Dosage": "50–100 U/kg IV/SC 3x/week",
        "Pediatric Dose": "50 U/kg IV/SC 3x/week",
        "Contraindications": "Uncontrolled hypertension, pure red cell aplasia"
    },
    "Blood transfusion": {
        "Dosage": "Depends on Hb deficit, typically 10 mL/kg PRBCs",
        "Pediatric Dose": "10–15 mL/kg PRBCs",
        "Contraindications": "Iron overload, religious objection"
    },
    "Amiodarone": {
        "Dosage": "200–400 mg/day oral or IV loading",
        "Pediatric Dose": "5–10 mg/kg/day",
        "Contraindications": "Severe sinus node dysfunction, iodine allergy, thyroid disease"
    },
    "Flecainide": {
        "Dosage": "100–200 mg/day divided BID",
        "Pediatric Dose": "1–8 mg/kg/day divided doses",
        "Contraindications": "Structural heart disease, previous MI"
    },
    "Sotalol": {
        "Dosage": "80–160 mg BID",
        "Pediatric Dose": "2–6 mg/kg/day divided doses",
        "Contraindications": "QT prolongation, asthma, bradycardia"
    },
    "Pacemaker": {
        "Dosage": "Device therapy",
        "Pediatric Dose": "Specialist use",
        "Contraindications": "Sepsis, inability to implant device"
    },
    "Ablation therapy": {
        "Dosage": "Procedure-specific",
        "Pediatric Dose": "Used in pediatric arrhythmias by specialists",
        "Contraindications": "Unfit for procedure, bleeding disorders"
    },
    "Anticoagulants": {
        "Dosage": "Warfarin: INR 2–3; DOACs as per agent",
        "Pediatric Dose": "Limited, weight-based dosing by specialists",
        "Contraindications": "Active bleeding, pregnancy (warfarin), severe liver disease"
    },
    "Electrical cardioversion": {
        "Dosage": "50–200 J synchronized shock",
        "Pediatric Dose": "0.5–1 J/kg initial, up to 4 J/kg",
        "Contraindications": "Digitalis toxicity, thrombus in atria"
    },
    "Vagal maneuvers": {
        "Dosage": "Carotid massage, Valsalva maneuver",
        "Pediatric Dose": "Blowing into syringe, cold stimulus to face",
        "Contraindications": "Carotid bruits, recent stroke/TIA"
    },
    "Adenosine": {
        "Dosage": "6 mg IV bolus, then 12 mg if needed",
        "Pediatric Dose": "0.1–0.2 mg/kg IV bolus",
        "Contraindications": "Asthma, heart block without pacemaker"
    },
    "Atropine": {
        "Dosage": "0.5 mg IV every 3–5 min (max 3 mg)",
        "Pediatric Dose": "0.02 mg/kg (min 0.1 mg, max 0.5 mg)",
        "Contraindications": "Glaucoma, urinary retention, tachyarrhythmias"
    },
    "Isoproterenol": {
        "Dosage": "2–10 mcg/min IV infusion",
        "Pediatric Dose": "0.05–1 mcg/kg/min IV",
        "Contraindications": "Tachyarrhythmias, MI"
    },
    "Dopamine": {
        "Dosage": "2–20 mcg/kg/min IV infusion",
        "Pediatric Dose": "Same as adults",
        "Contraindications": "Pheochromocytoma, tachyarrhythmias"
    },
    "Fludrocortisone": {
        "Dosage": "0.1–0.2 mg daily",
        "Pediatric Dose": "0.05–0.2 mg daily",
        "Contraindications": "Systemic infections, heart failure"
    },
    "Midodrine": {
        "Dosage": "2.5–10 mg TDS",
        "Pediatric Dose": "Not established",
        "Contraindications": "Severe organic heart disease, supine hypertension"
    },
    "Increased salt intake": {
        "Dosage": "Dietary modification",
        "Pediatric Dose": "With caution in children",
        "Contraindications": "Heart failure, renal disease"
    },
    "IV fluids": {
        "Dosage": "500–1000 mL bolus NS",
        "Pediatric Dose": "20 mL/kg bolus",
        "Contraindications": "Pulmonary edema, heart failure"
    },
    "Vasopressors": {
        "Dosage": "Norepinephrine 0.05–1 mcg/kg/min",
        "Pediatric Dose": "Same dosing per kg",
        "Contraindications": "Uncorrected hypovolemia"
    },
    "Compression stockings": {
        "Dosage": "Wear daily",
        "Pediatric Dose": "Rarely used",
        "Contraindications": "Severe PAD, skin infection"
    },
    "Antiplatelet therapy": {
        "Dosage": "Aspirin 75–325 mg daily, Clopidogrel 75 mg daily",
        "Pediatric Dose": "Avoid aspirin in children; clopidogrel 0.2 mg/kg/day (specialist use)",
        "Contraindications": "Active bleeding, peptic ulcer disease"
    },
    "Cilostazol": {
        "Dosage": "100 mg BID",
        "Pediatric Dose": "Not established",
        "Contraindications": "Heart failure, bleeding disorders"
    },
    "Foot care": {
        "Dosage": "Daily inspection, hygiene, podiatry review",
        "Pediatric Dose": "Applicable to all ages",
        "Contraindications": "None"
    },
    "Empiric IV antibiotics": {
        "Dosage": "Vancomycin + Ceftriaxone (weight-based dosing)",
        "Pediatric Dose": "Vancomycin 15 mg/kg + Ceftriaxone 50 mg/kg",
        "Contraindications": "Allergy to components"
    },
    "Tailored antibiotics": {
        "Dosage": "Based on culture/sensitivity",
        "Pediatric Dose": "Weight-based",
        "Contraindications": "Drug-specific"
    },
    "Surgery (valve replacement)": {
        "Dosage": "Surgical procedure",
        "Pediatric Dose": "Applicable in congenital endocarditis",
        "Contraindications": "High surgical risk"
    },
    "Prophylactic antibiotics": {
        "Dosage": "Amoxicillin 2 g PO before procedure",
        "Pediatric Dose": "50 mg/kg PO",
        "Contraindications": "Penicillin allergy"
    },
    "Prostaglandin E1": {
        "Dosage": "0.01–0.05 mcg/kg/min IV",
        "Pediatric Dose": "Same (neonatal use)",
        "Contraindications": "Respiratory distress syndrome without ductal-dependent lesion"
    },
    "Oxygen therapy": {
        "Dosage": "Titrate to keep SpO2 > 94%",
        "Pediatric Dose": "Same principle",
        "Contraindications": "Caution in COPD, premature infants"
    },
    "Fluid resuscitation": {
        "Dosage": "30 mL/kg crystalloid within 3 hours",
        "Pediatric Dose": "20 mL/kg bolus",
        "Contraindications": "Pulmonary edema"
    },
    "Inotropes": {
        "Dosage": "Dobutamine 2–20 mcg/kg/min IV",
        "Pediatric Dose": "Same dosing per kg",
        "Contraindications": "Obstructive cardiomyopathy"
    },
    "Steroids": {
        "Dosage": "Hydrocortisone 100 mg IV q8h",
        "Pediatric Dose": "2 mg/kg/dose IV q6h",
        "Contraindications": "Systemic fungal infection"
    },
    "Thrombolytics": {
        "Dosage": "Alteplase 15 mg IV bolus + infusion",
        "Pediatric Dose": "0.9 mg/kg (max 90 mg)",
        "Contraindications": "Active bleeding, recent stroke, uncontrolled hypertension"
    },
    "Clopidogrel": {
        "Dosage": "75 mg daily",
        "Pediatric Dose": "0.2 mg/kg/day (specialist use)",
        "Contraindications": "Active bleeding, severe liver disease"
    },
    "Heparin": {
        "Dosage": "IV bolus 60–70 U/kg then infusion 12–15 U/kg/h",
        "Pediatric Dose": "Same, adjust by aPTT",
        "Contraindications": "HIT, active bleeding"
    },
    "Morphine": {
        "Dosage": "2–5 mg IV every 4h PRN",
        "Pediatric Dose": "0.1–0.2 mg/kg/dose IV",
        "Contraindications": "Respiratory depression, hypotension"
    },
    "Timely reperfusion": {
        "Dosage": "PCI within 90 min or thrombolysis within 30 min",
        "Pediatric Dose": "N/A",
        "Contraindications": "Same as PCI/thrombolysis"
    },
    "Lidocaine": {
        "Dosage": "1–1.5 mg/kg IV bolus, then infusion 1–4 mg/min",
        "Pediatric Dose": "1 mg/kg IV bolus",
        "Contraindications": "Severe SA/AV block, allergy"
    },
    "Magnesium": {
        "Dosage": "1–2 g IV over 15 min",
        "Pediatric Dose": "25–50 mg/kg IV",
        "Contraindications": "Renal failure, heart block"
    },
    "Valve replacement": {
        "Dosage": "TAVI or surgical procedure",
        "Pediatric Dose": "Rare in children, congenital valve disease",
        "Contraindications": "Severe comorbidities, infection"
    },
    "Balloon valvuloplasty": {
        "Dosage": "Interventional procedure",
        "Pediatric Dose": "Used in congenital stenosis",
        "Contraindications": "Active endocarditis, severe AR"
    },
    "Heart transplant": {
        "Dosage": "Surgical procedure",
        "Pediatric Dose": "Also in pediatric cardiomyopathy",
        "Contraindications": "Active malignancy, infection, non-adherence"
    },
    "Genetic counseling/testing": {
        "Dosage": "Consultation-based",
        "Pediatric Dose": "Applicable",
        "Contraindications": "None"
    },
    "Alcohol abstinence": {
        "Dosage": "Lifestyle modification",
        "Pediatric Dose": "Not applicable",
        "Contraindications": "None"
    },
    "Inferior vena cava filter": {
        "Dosage": "Implantation procedure",
        "Pediatric Dose": "Rarely used in children",
        "Contraindications": "Sepsis, lack of access"
    },
    "Embolectomy": {
        "Dosage": "Surgical removal",
        "Pediatric Dose": "Specialist use",
        "Contraindications": "Unfit for surgery"
    },
    "Long-term anticoagulation": {
        "Dosage": "Warfarin (INR 2–3) or DOACs",
        "Pediatric Dose": "Specialist weight-based dosing",
        "Contraindications": "Active bleeding, pregnancy (warfarin)"
    },
    "Ranolazine": {
        "Dosage": "500 mg twice daily, may increase to 1000 mg twice daily",
        "Pediatric Dose": "Not established",
        "Contraindications": "QT prolongation, hepatic impairment, strong CYP3A inhibitors",
        "Drug Interactions": "Avoid with ketoconazole, clarithromycin, other QT-prolonging drugs"
    },
    "Aldosterone antagonists": {
        "Dosage": "Spironolactone 25–50 mg/day; Eplerenone 25–50 mg/day",
        "Pediatric Dose": "Spironolactone 1–3 mg/kg/day (max 100 mg)",
        "Contraindications": "Hyperkalemia, severe renal impairment, Addison’s disease",
        "Drug Interactions": "ACE inhibitors, ARBs, potassium supplements → hyperkalemia risk"
    },
    "Hydralazine with nitrates": {
        "Dosage": "Hydralazine 25–75 mg three times daily + Isosorbide dinitrate 20–40 mg three times daily",
        "Pediatric Dose": "Hydralazine 0.75–7.5 mg/kg/day divided doses",
        "Contraindications": "Severe hypotension, hypertrophic cardiomyopathy",
        "Drug Interactions": "Other vasodilators, PDE5 inhibitors (e.g. sildenafil)"
    },
    "SGLT2 inhibitors": {
        "Dosage": "Dapagliflozin 10 mg once daily; Empagliflozin 10 mg once daily",
        "Pediatric Dose": "Not approved for <18 years",
        "Contraindications": "Severe renal impairment, type 1 diabetes, ketoacidosis",
        "Drug Interactions": "Diuretics (↑ dehydration risk), insulin (↑ hypoglycemia risk)"
    },
    "ICD (Implantable Cardioverter-Defibrillator)": {
        "Dosage": "Device-based intervention; no medication dosing",
        "Pediatric Dose": "Specialist decision only",
        "Contraindications": "Severe comorbidities limiting life expectancy, infection at implant site",
        "Drug Interactions": "Electromagnetic interference from MRI, certain devices"
    },
    "CRT (Cardiac Resynchronization Therapy)": {
        "Dosage": "Device-based therapy, improves LV synchrony",
        "Pediatric Dose": "Specialist decision only",
        "Contraindications": "Narrow QRS <120 ms, non-responders",
        "Drug Interactions": "Same as ICD (device interference)"
    },
    "Lifestyle modifications (low sodium diet, fluid restriction, exercise)": {
        "Dosage": "Daily sodium <2g; fluid <1.5–2L/day; regular aerobic exercise",
        "Pediatric Dose": "Adapted per age and growth needs",
        "Contraindications": "Severe decompensated heart failure (delay exercise until stable)",
        "Drug Interactions": "None"
    },
    "Flecainide": {
        "Dosage": "50–150 mg twice daily",
        "Pediatric Dose": "2–8 mg/kg/day divided doses",
        "Contraindications": "Structural heart disease, prior MI, QT prolongation",
        "Drug Interactions": "Amiodarone, verapamil, CYP2D6 inhibitors"
    },
    "Sotalol": {
        "Dosage": "80–160 mg twice daily",
        "Pediatric Dose": "2–6 mg/kg/day divided doses",
        "Contraindications": "Asthma, QT prolongation, renal impairment",
        "Drug Interactions": "Other QT-prolonging drugs, digoxin"
    },
    "Fludrocortisone": {
        "Dosage": "0.1–0.2 mg once daily",
        "Pediatric Dose": "0.05–0.2 mg/day",
        "Contraindications": "Systemic fungal infections, heart failure, uncontrolled hypertension",
        "Drug Interactions": "Diuretics, anticoagulants, digoxin"
    },
    "Midodrine": {
        "Dosage": "2.5–10 mg three times daily",
        "Pediatric Dose": "Not established",
        "Contraindications": "Severe organic heart disease, acute renal failure, hypertension",
        "Drug Interactions": "MAO inhibitors, other vasopressors"
    },
    "Increased salt intake": {
        "Dosage": "Liberalized dietary salt, typically >10 g/day",
        "Pediatric Dose": "Adjusted per pediatric nephrology guidance",
        "Contraindications": "Heart failure, chronic kidney disease, hypertension",
        "Drug Interactions": "Reduces efficacy of antihypertensives"
    },
    "IV fluids": {
        "Dosage": "0.9% saline bolus 500–1000 mL (adults); children 20 mL/kg",
        "Pediatric Dose": "20 mL/kg per bolus",
        "Contraindications": "Heart failure, pulmonary edema",
        "Drug Interactions": "None"
    },
    "Vasopressors (in ICU)": {
        "Dosage": "Norepinephrine 0.05–1 mcg/kg/min IV infusion (titrated)",
        "Pediatric Dose": "Same drugs, weight-based infusion",
        "Contraindications": "Uncorrected hypovolemia",
        "Drug Interactions": "MAO inhibitors, tricyclic antidepressants"
    },
    "Compression stockings": {
        "Dosage": "20–40 mmHg graduated compression stockings",
        "Pediatric Dose": "Specialist fitting required",
        "Contraindications": "Severe peripheral arterial disease, skin infections",
        "Drug Interactions": "None"
    },
    "Discontinue causative medications": {
        "Dosage": "Stop medications causing hypotension (e.g. antihypertensives, diuretics)",
        "Pediatric Dose": "Same principle",
        "Contraindications": "Underlying disease may worsen after discontinuation",
        "Drug Interactions": "Depends on the withdrawn drug"
    },
    "Anticoagulants (Warfarin, DOACs)": {
        "Dosage": "Warfarin dose titrated by INR; DOACs (e.g. Apixaban 5 mg bid, Rivaroxaban 20 mg od)",
        "Pediatric Dose": "Warfarin: age/weight adjusted with INR monitoring",
        "Contraindications": "Active bleeding, pregnancy (warfarin), severe renal/hepatic impairment",
        "Drug Interactions": "Antiplatelets, NSAIDs, CYP3A4 inhibitors/inducers"
    },
    "Electrical cardioversion": {
        "Dosage": "Synchronized shock (50–200 J, escalating as needed)",
        "Pediatric Dose": "0.5–1 J/kg (may increase to 2 J/kg)",
        "Contraindications": "Presence of left atrial thrombus (unless anticoagulated)",
        "Drug Interactions": "None"
    },
    "Ablation": {
        "Dosage": "Catheter-based ablation procedure",
        "Pediatric Dose": "Specialist pediatric electrophysiology decision",
        "Contraindications": "Severe comorbidities, non-inducible arrhythmia",
        "Drug Interactions": "Anticoagulation management peri-procedure"
    },
    "Rate control or rhythm control strategies": {
        "Dosage": "Choice of beta-blocker, calcium channel blocker, or antiarrhythmic",
        "Pediatric Dose": "Specialist-guided",
        "Contraindications": "Depends on chosen drug",
        "Drug Interactions": "Depends on chosen drug"
    },
     "Dopamine (for symptomatic cases)": {
        "Dosage": "2–10 mcg/kg/min IV infusion, titrate to effect.",
        "Pediatric Dose": "Same dosing range (2–10 mcg/kg/min IV infusion).",
        "Contraindications": "Tachyarrhythmias, pheochromocytoma, uncorrected tachycardia."
    },
    "Stop AV-nodal blocking drugs (e.g., beta-blockers, CCBs)": {
        "Dosage": "Discontinue offending drugs immediately.",
        "Pediatric Dose": "Same principle in children.",
        "Contraindications": "Do not stop if drug is essential (e.g., life-threatening arrhythmia under control)."
    },
    "Antiplatelet therapy (aspirin, clopidogrel)": {
        "Dosage": "Aspirin 75–325 mg/day; Clopidogrel 75 mg/day.",
        "Pediatric Dose": "Aspirin: 3–5 mg/kg/day (rarely used in children except in Kawasaki disease); Clopidogrel: 0.2 mg/kg/day.",
        "Contraindications": "Active bleeding, severe liver disease, aspirin allergy, peptic ulcer."
    },
    "Exercise therapy": {
        "Dosage": "Moderate aerobic exercise 30–45 minutes, 5 times/week.",
        "Pediatric Dose": "Age-appropriate supervised physical activity.",
        "Contraindications": "Unstable angina, decompensated heart failure, severe aortic stenosis."
    },
    "Angioplasty or bypass (if severe)": {
        "Dosage": "Percutaneous coronary intervention (PCI) with stenting or coronary artery bypass graft (CABG).",
        "Pediatric Dose": "Rarely indicated; congenital heart disease surgery if needed.",
        "Contraindications": "Severe comorbidities making surgery/PCI unsafe."
    },
    "Smoking cessation": {
        "Dosage": "Behavioral therapy + nicotine replacement (patch, gum) or pharmacologic agents (varenicline, bupropion).",
        "Pediatric Dose": "Not recommended in children; focus on counseling and prevention.",
        "Contraindications": "Varenicline/bupropion contraindicated in seizure disorder or severe psychiatric illness."
    },
    "Foot care (especially in diabetics)": {
        "Dosage": "Daily inspection, moisturization, proper footwear, podiatry visits.",
        "Pediatric Dose": "Same principles for diabetic children/adolescents.",
        "Contraindications": "None."
    },

    # Infective Endocarditis
    "Empiric IV antibiotics (Vancomycin + Ceftriaxone)": {
        "Dosage": "Vancomycin 15–20 mg/kg IV q8–12h + Ceftriaxone 2 g IV daily.",
        "Pediatric Dose": "Vancomycin 15 mg/kg IV q6h + Ceftriaxone 50 mg/kg IV daily.",
        "Contraindications": "Allergy to beta-lactams or glycopeptides (adjust regimen)."
    },
    "Tailored antibiotics": {
        "Dosage": "Based on culture/sensitivity (e.g., penicillin, nafcillin, gentamicin).",
        "Pediatric Dose": "Adjusted by weight and renal function.",
        "Contraindications": "Depends on specific antibiotic used."
    },
    "Surgery (valve replacement if needed)": {
        "Dosage": "Valve repair or replacement when indicated (severe regurgitation, abscess, refractory infection).",
        "Pediatric Dose": "Performed in pediatric cardiac centers when needed.",
        "Contraindications": "High surgical risk, poor prognosis from comorbidities."
    },
    "Echocardiographic monitoring": {
        "Dosage": "Baseline TTE/TEE and follow-up imaging as clinically indicated.",
        "Pediatric Dose": "Same approach in children.",
        "Contraindications": "None."
    },
    "Prophylactic antibiotics before dental procedures (in high-risk patients)": {
        "Dosage": "Amoxicillin 2 g PO 30–60 min before procedure (adults).",
        "Pediatric Dose": "Amoxicillin 50 mg/kg PO 30–60 min before procedure.",
        "Contraindications": "Amoxicillin allergy → use clindamycin or azithromycin."
    },

    # Cyanotic Heart Disease
    "Surgical repair": {
        "Dosage": "Depends on defect type (e.g., Tetralogy of Fallot repair, arterial switch, shunt placement).",
        "Pediatric Dose": "Specialized congenital cardiac surgery in pediatric cardiac centers.",
        "Contraindications": "Unstable patient not optimized for surgery, severe comorbidities."
    },
    "Prostaglandin E1 (to keep ductus open)": {
        "Dosage": "0.05–0.1 mcg/kg/min IV infusion, titrate to lowest effective dose.",
        "Pediatric Dose": "Same as dosage; mainly used in neonates with duct-dependent lesions.",
        "Contraindications": "Apnea risk (requires ventilatory support), caution in respiratory distress."
    },
    "Oxygen therapy": {
        "Dosage": "Supplemental O₂ via nasal cannula, mask, or ventilation as needed.",
        "Pediatric Dose": "Titrate to maintain adequate oxygen saturation (avoid hyperoxia in duct-dependent lesions).",
        "Contraindications": "Avoid excessive oxygen in some duct-dependent lesions (may worsen shunting)."
    },
    "Management of complications": {
        "Dosage": "Includes treatment of polycythemia, arrhythmias, infection prevention.",
        "Pediatric Dose": "Supportive therapies (fluids, electrolytes, hematocrit control) adjusted to age/weight.",
        "Contraindications": "Depends on complication and therapy."
    },
    "Long-term follow-up in congenital heart clinic": {
        "Dosage": "Regular echocardiography, ECG, cardiac MRI, functional assessments.",
        "Pediatric Dose": "Follow-up schedules adapted to age, growth, and defect type.",
        "Contraindications": "None."
    },
     "Shock": {
        "Fluid resuscitation": {
            "Dosage": "Crystalloids (0.9% saline or Ringer lactate) 20–30 mL/kg IV bolus",
            "Pediatric Dose": "20 mL/kg IV bolus, repeat as needed",
            "Contraindications": "Caution in cardiogenic shock (risk of pulmonary edema)"
        },
        "Vasopressors (Norepinephrine, Dopamine)": {
            "Dosage": "Norepinephrine: 0.05–1 mcg/kg/min IV infusion; Dopamine: 2–20 mcg/kg/min IV infusion",
            "Pediatric Dose": "Similar, titrate to effect",
            "Contraindications": "Tachyarrhythmias, pheochromocytoma, hypovolemia without resuscitation"
        },
        "Inotropes (Dobutamine)": {
            "Dosage": "2–20 mcg/kg/min IV infusion, titrate to response",
            "Pediatric Dose": "Same range, titrate carefully",
            "Contraindications": "Severe hypotension without vasopressors"
        },
        "Antibiotics (if septic)": {
            "Dosage": "Empiric broad-spectrum (e.g., Piperacillin-tazobactam or Meropenem) IV",
            "Pediatric Dose": "Weight-based dosing depending on antibiotic",
            "Contraindications": "Drug-specific allergy"
        },
        "Steroids (in adrenal crisis)": {
            "Dosage": "Hydrocortisone 100 mg IV bolus, then 50 mg IV q6h",
            "Pediatric Dose": "2 mg/kg IV bolus, then 1–2 mg/kg q6h",
            "Contraindications": "Systemic fungal infections"
        },
        "Treat underlying cause": {
            "Dosage": "Depends on cause (e.g., control bleeding, treat arrhythmia, revascularization)",
            "Pediatric Dose": "N/A",
            "Contraindications": "None"
        },
        "Classify shock type": {
            "Dosage": "Diagnostic/therapeutic step, not a drug",
            "Pediatric Dose": "N/A",
            "Contraindications": "N/A"
        }
    },

    "Acute Coronary Syndrome": {
        "Antiplatelets (Clopidogrel)": {
            "Dosage": "Clopidogrel 300–600 mg loading, then 75 mg daily",
            "Pediatric Dose": "Not routinely used in children",
            "Contraindications": "Active bleeding, intracranial hemorrhage"
        },
        "PCI": {
            "Dosage": "Primary percutaneous coronary intervention (angioplasty ± stent)",
            "Pediatric Dose": "N/A",
            "Contraindications": "No access to cath lab, severe comorbidities"
        },
        "Heparin": {
            "Dosage": "Unfractionated heparin 60 IU/kg IV bolus (max 4000 IU), then infusion 12 IU/kg/hr",
            "Pediatric Dose": "50 IU/kg IV bolus, then 15 IU/kg/hr infusion",
            "Contraindications": "Active bleeding, HIT (heparin-induced thrombocytopenia)"
        },
        "Oxygen": {
            "Dosage": "2–4 L/min via nasal cannula if SpO2 < 90%",
            "Pediatric Dose": "Adjust to maintain SpO2 > 94%",
            "Contraindications": "Avoid hyperoxia (can increase oxidative stress)"
        },
        "Morphine (for pain)": {
            "Dosage": "2–4 mg IV, repeat q5–15min as needed",
            "Pediatric Dose": "0.1 mg/kg IV every 2–4h as needed",
            "Contraindications": "Hypotension, respiratory depression"
        },
        "Timely reperfusion (door-to-balloon time)": {
            "Dosage": "PCI within 90 minutes of first medical contact",
            "Pediatric Dose": "N/A",
            "Contraindications": "No PCI availability → fibrinolysis alternative"
        }
    },

    "Arrhythmias": {
        "ICD": {
            "Dosage": "Implantable cardioverter defibrillator placement",
            "Pediatric Dose": "Available for selected pediatric cases",
            "Contraindications": "Limited life expectancy, severe comorbidities"
        },
        "Magnesium (if torsades de pointes)": {
            "Dosage": "2 g IV over 1–2 min, may repeat",
            "Pediatric Dose": "25–50 mg/kg IV (max 2 g per dose)",
            "Contraindications": "Severe renal failure, heart block"
        }
    },

    "Valvular Disease": {
        "Valve replacement (TAVI or surgical)": {
            "Dosage": "Transcatheter or surgical replacement depending on valve and patient",
            "Pediatric Dose": "N/A",
            "Contraindications": "Inoperable cases, contraindications to anticoagulation"
        },
        "Medical management (temporary)": {
            "Dosage": "Diuretics, vasodilators, anticoagulation as bridge",
            "Pediatric Dose": "Weight-based dosing for drugs",
            "Contraindications": "Drug-specific"
        }
    },

    "Heart Failure": {
        "Heart transplant (end-stage)": {
            "Dosage": "Surgical replacement of failing heart",
            "Pediatric Dose": "Available in pediatric centers",
            "Contraindications": "Severe comorbidities, active infection, cancer"
        },
        "Risk stratification": {
            "Dosage": "NYHA class, biomarkers (BNP), exercise tolerance",
            "Pediatric Dose": "N/A",
            "Contraindications": "N/A"
        }
    },

    "Pulmonary Embolism": {
        "Anticoagulants (Heparin, DOACs)": {
            "Dosage": "Heparin IV bolus then infusion; DOACs (e.g., Apixaban 10 mg BID × 7 days, then 5 mg BID)",
            "Pediatric Dose": "Weight-based; LMWH preferred",
            "Contraindications": "Active bleeding, recent hemorrhagic stroke"
        },
        "Embolectomy (rare/severe)": {
            "Dosage": "Surgical or catheter-directed clot removal",
            "Pediatric Dose": "Rarely performed in children",
            "Contraindications": "High surgical risk, small/subsegmental emboli"
        }
    }
}


# Drug Interactions
dangerous_combinations = [
    {"Drug A": "Aspirin", "Drug B": "Warfarin", "Risk": "⚠️ High bleeding risk"},
    {"Drug A": "Aspirin", "Drug B": "Ibuprofen", "Risk": "⚠️ GI bleeding and reduced antiplatelet effect"},
    {"Drug A": "Aspirin", "Drug B": "SSRIs", "Risk": "⚠️ Increased bleeding risk"},
    {"Drug A": "Aspirin", "Drug B": "Corticosteroids", "Risk": "⚠️ Increased risk of GI ulcers/bleeding"},
    {"Drug A": "Aspirin", "Drug B": "Methotrexate", "Risk": "⚠️ Methotrexate toxicity"},
    {"Drug A": "Aspirin", "Drug B": "Lithium", "Risk": "⚠️ Increased lithium levels and toxicity"},
    {"Drug A": "Aspirin", "Drug B": "ACE inhibitors", "Risk": "⚠️ Reduced renal function, especially in elderly"},
    {"Drug A": "Aspirin", "Drug B": "Diuretics", "Risk": "⚠️ Increased renal toxicity"},
    {"Drug A": "ACE inhibitors", "Drug B": "Potassium supplements", "Risk": "⚠️ Hyperkalemia"},
    {"Drug A": "Beta-blockers", "Drug B": "Calcium channel blockers", "Risk": "⚠️ Risk of bradycardia or heart block"},
    {"Drug A": "Thrombolytics", "Drug B": "NSAIDs", "Risk": "⚠️ Increased bleeding risk"},
    {"Drug A": "Diuretics", "Drug B": "Lithium", "Risk": "⚠️ Toxic lithium levels"},

# ➕ Dopamine Dangerous Interactions
{"Drug A": "Dopamine", "Drug B": "MAO inhibitors (e.g. phenelzine, tranylcypromine)", "Risk": "⚠️ Hypertensive crisis, arrhythmias due to potentiated catecholamine effect"},
{"Drug A": "Dopamine", "Drug B": "Tricyclic antidepressants", "Risk": "⚠️ Exaggerated pressor effect → severe hypertension, tachyarrhythmias"},
{"Drug A": "Dopamine", "Drug B": "Halogenated anesthetics (e.g. halothane, isoflurane)", "Risk": "⚠️ Increased myocardial sensitivity → ventricular arrhythmias"},
{"Drug A": "Dopamine", "Drug B": "Non-selective beta-blockers (e.g. propranolol)", "Risk": "⚠️ Reduced cardiac stimulation → risk of unopposed vasoconstriction, hypertension"},
{"Drug A": "Dopamine", "Drug B": "Ergot alkaloids (e.g. ergotamine)", "Risk": "⚠️ Severe vasoconstriction → risk of ischemia, gangrene"},
{"Drug A": "Dopamine", "Drug B": "Oxytocics (e.g. oxytocin)", "Risk": "⚠️ Enhanced vasopressor effect → hypertensive crisis"},

# ➕ Fludrocortisone Dangerous Interactions
{"Drug A": "Fludrocortisone", "Drug B": "Diuretics (loop, thiazides)", "Risk": "⚠️ Severe hypokalemia → arrhythmias, muscle weakness"},
{"Drug A": "Fludrocortisone", "Drug B": "Digoxin", "Risk": "⚠️ Increased risk of digoxin toxicity due to hypokalemia (arrhythmias)"},
{"Drug A": "Fludrocortisone", "Drug B": "Amphotericin B (IV)", "Risk": "⚠️ Enhanced potassium loss → severe hypokalemia, nephrotoxicity"},
{"Drug A": "Fludrocortisone", "Drug B": "Anticoagulants (warfarin, DOACs)", "Risk": "⚠️ Altered anticoagulant response (enhanced or reduced effect) → bleeding or thrombosis"},
{"Drug A": "Fludrocortisone", "Drug B": "NSAIDs", "Risk": "⚠️ Increased risk of GI bleeding and reduced renal perfusion → nephrotoxicity"},
{"Drug A": "Fludrocortisone", "Drug B": "Vaccines (live attenuated)", "Risk": "⚠️ Reduced immune response, risk of uncontrolled infection"},
{"Drug A": "Fludrocortisone", "Drug B": "Other corticosteroids", "Risk": "⚠️ Additive effects → hypertension, edema, severe hypokalemia"},


# ➕ Midodrine Dangerous Interactions
{"Drug A": "Midodrine", "Drug B": "MAO inhibitors (phenelzine, tranylcypromine)", "Risk": "⚠️ Hypertensive crisis due to excessive vasoconstriction"},
{"Drug A": "Midodrine", "Drug B": "Other sympathomimetics (pseudoephedrine, phenylephrine, epinephrine)", "Risk": "⚠️ Additive pressor effect → severe hypertension, arrhythmias"},
{"Drug A": "Midodrine", "Drug B": "Alpha-adrenergic blockers (prazosin, doxazosin)", "Risk": "⚠️ Antagonistic effect → reduced efficacy of both drugs"},
{"Drug A": "Midodrine", "Drug B": "Digoxin", "Risk": "⚠️ Increased risk of bradycardia and arrhythmias"},
{"Drug A": "Midodrine", "Drug B": "Beta-blockers", "Risk": "⚠️ Exaggerated bradycardia and conduction abnormalities"},
{"Drug A": "Midodrine", "Drug B": "Tricyclic antidepressants (amitriptyline, imipramine)", "Risk": "⚠️ Potentiation of hypertensive effects"},
{"Drug A": "Midodrine", "Drug B": "Corticosteroids (fludrocortisone)", "Risk": "⚠️ Increased risk of supine hypertension and fluid retention"},

# ➕ Vasopressors Dangerous Interactions

{"Drug A": "Norepinephrine", "Drug B": "MAO inhibitors (phenelzine, tranylcypromine)", "Risk": "⚠️ Hypertensive crisis, arrhythmias"},
{"Drug A": "Norepinephrine", "Drug B": "Tricyclic antidepressants (amitriptyline, imipramine)", "Risk": "⚠️ Potentiated pressor response, severe hypertension"},
{"Drug A": "Norepinephrine", "Drug B": "Halogenated anesthetics (halothane, isoflurane)", "Risk": "⚠️ Increased risk of ventricular arrhythmias"},
{"Drug A": "Norepinephrine", "Drug B": "Ergot alkaloids (ergotamine)", "Risk": "⚠️ Excessive vasoconstriction, ischemia"},

{"Drug A": "Epinephrine", "Drug B": "Nonselective beta-blockers (propranolol)", "Risk": "⚠️ Unopposed alpha stimulation → severe hypertension, reflex bradycardia"},
{"Drug A": "Epinephrine", "Drug B": "MAO inhibitors", "Risk": "⚠️ Hypertensive crisis"},
{"Drug A": "Epinephrine", "Drug B": "Tricyclic antidepressants", "Risk": "⚠️ Increased pressor effect"},
{"Drug A": "Epinephrine", "Drug B": "Halogenated anesthetics", "Risk": "⚠️ High risk of arrhythmias"},
{"Drug A": "Epinephrine", "Drug B": "Cocaine", "Risk": "⚠️ Hypertension, arrhythmias, sudden death"},

{"Drug A": "Phenylephrine", "Drug B": "MAO inhibitors", "Risk": "⚠️ Hypertensive crisis"},
{"Drug A": "Phenylephrine", "Drug B": "Ergot derivatives", "Risk": "⚠️ Severe vasospasm, ischemia"},
{"Drug A": "Phenylephrine", "Drug B": "Tricyclic antidepressants", "Risk": "⚠️ Exaggerated hypertension"},
{"Drug A": "Phenylephrine", "Drug B": "Beta-blockers", "Risk": "⚠️ Unopposed alpha effect → severe hypertension"},

{"Drug A": "Vasopressin", "Drug B": "SSRIs, TCAs, carbamazepine", "Risk": "⚠️ Increased risk of hyponatremia (SIADH potentiation)"},
{"Drug A": "Vasopressin", "Drug B": "Loop diuretics", "Risk": "⚠️ Additive risk of hyponatremia"},
{"Drug A": "Vasopressin", "Drug B": "Lithium", "Risk": "⚠️ Reduced antidiuretic effect of vasopressin"},
{"Drug A": "Vasopressin", "Drug B": "Indomethacin", "Risk": "⚠️ Potentiates antidiuretic effect → water intoxication"},
#cilostazol
{"Drug A": "Cilostazol", "Drug B": "Strong CYP3A4 inhibitors (ketoconazole, itraconazole, clarithromycin)", "Risk": "⚠️ Increased cilostazol levels → bleeding risk, arrhythmias"},
{"Drug A": "Cilostazol", "Drug B": "Strong CYP2C19 inhibitors (omeprazole, fluconazole)", "Risk": "⚠️ Increased cilostazol concentration → toxicity"},
{"Drug A": "Cilostazol", "Drug B": "Anticoagulants (warfarin, heparin, DOACs)", "Risk": "⚠️ Increased risk of serious bleeding"},
{"Drug A": "Cilostazol", "Drug B": "Antiplatelet drugs (aspirin, clopidogrel, ticagrelor)", "Risk": "⚠️ Additive bleeding risk"},
{"Drug A": "Cilostazol", "Drug B": "Antiarrhythmics (amiodarone, sotalol, quinidine)", "Risk": "⚠️ QT prolongation, ventricular arrhythmias"},
{"Drug A": "Cilostazol", "Drug B": "Statins (simvastatin, lovastatin)", "Risk": "⚠️ Increased myopathy/rhabdomyolysis risk"},

# Empiric IV antibiotics
{"Drug A": "Empiric IV antibiotics", "Drug B": "Warfarin", "Risk": "⚠️ Potentiated anticoagulant effect → major bleeding risk"},
{"Drug A": "Empiric IV antibiotics", "Drug B": "Methotrexate", "Risk": "⚠️ Reduced clearance → severe toxicity"},
{"Drug A": "Empiric IV antibiotics", "Drug B": "Aminoglycosides (gentamicin, tobramycin)", "Risk": "⚠️ Additive nephrotoxicity and ototoxicity"},
{"Drug A": "Empiric IV antibiotics", "Drug B": "Vancomycin", "Risk": "⚠️ Increased nephrotoxicity risk"},
{"Drug A": "Empiric IV antibiotics", "Drug B": "QT-prolonging drugs (amiodarone, sotalol, fluoroquinolones)", "Risk": "⚠️ Increased QT prolongation → torsades de pointes"},
{"Drug A": "Empiric IV antibiotics", "Drug B": "Cyclosporine / Tacrolimus", "Risk": "⚠️ Severe nephrotoxicity and neurotoxicity"},

# Prostaglandin E1
{"Drug A": "Prostaglandin E1", "Drug B": "Antihypertensives (beta-blockers, ACE inhibitors)", "Risk": "⚠️ Additive hypotension, risk of syncope/shock"},
{"Drug A": "Prostaglandin E1", "Drug B": "Anticoagulants (heparin, warfarin, DOACs)", "Risk": "⚠️ Increased bleeding risk"},
{"Drug A": "Prostaglandin E1", "Drug B": "Vasodilators (nitrates, hydralazine)", "Risk": "⚠️ Excessive vasodilation → severe hypotension"},
{"Drug A": "Prostaglandin E1", "Drug B": "NSAIDs (ibuprofen, indomethacin)", "Risk": "⚠️ Reduced efficacy of prostaglandins"},
{"Drug A": "Prostaglandin E1", "Drug B": "Corticosteroids", "Risk": "⚠️ Possible antagonism of prostaglandin effects"},

# Inotropes (Dobutamine, Dopamine, Milrinone)
{"Drug A": "Inotropes", "Drug B": "MAO inhibitors (phenelzine, tranylcypromine)", "Risk": "⚠️ Hypertensive crisis, arrhythmias"},
{"Drug A": "Inotropes", "Drug B": "Beta-blockers (metoprolol, propranolol)", "Risk": "⚠️ Antagonism of inotropic effect, worsening heart failure"},
{"Drug A": "Inotropes", "Drug B": "Halogenated anesthetics (halothane, isoflurane)", "Risk": "⚠️ Increased risk of arrhythmias"},
{"Drug A": "Inotropes", "Drug B": "Digoxin", "Risk": "⚠️ Additive arrhythmogenic effect"},
{"Drug A": "Inotropes", "Drug B": "Diuretics (furosemide, bumetanide)", "Risk": "⚠️ Hypokalemia → potentiates arrhythmias with inotropes"},
{"Drug A": "Inotropes", "Drug B": "Other vasopressors (norepinephrine, epinephrine)", "Risk": "⚠️ Excessive vasoconstriction, tachyarrhythmias, ischemia"},

# Steroids (Corticosteroids)
{"Drug A": "Steroids", "Drug B": "NSAIDs (ibuprofen, aspirin, naproxen)", "Risk": "⚠️ Increased risk of GI bleeding and ulceration"},
{"Drug A": "Steroids", "Drug B": "Anticoagulants (warfarin, heparin, DOACs)", "Risk": "⚠️ Altered anticoagulant effect, ↑ bleeding risk"},
{"Drug A": "Steroids", "Drug B": "Antidiabetic drugs (insulin, metformin, sulfonylureas)", "Risk": "⚠️ Reduced efficacy → hyperglycemia"},
{"Drug A": "Steroids", "Drug B": "Vaccines (live attenuated – MMR, varicella)", "Risk": "⚠️ Severe infection risk due to immunosuppression"},
{"Drug A": "Steroids", "Drug B": "CYP3A4 inhibitors (ketoconazole, ritonavir)", "Risk": "⚠️ Increased steroid toxicity (Cushing’s, adrenal suppression)"},
{"Drug A": "Steroids", "Drug B": "CYP3A4 inducers (rifampin, phenytoin, carbamazepine)", "Risk": "⚠️ Decreased steroid efficacy"},
{"Drug A": "Steroids", "Drug B": "Diuretics (furosemide, thiazides)", "Risk": "⚠️ Hypokalemia potentiation → arrhythmias risk"},
{"Drug A": "Steroids", "Drug B": "Digoxin", "Risk": "⚠️ Hypokalemia-induced digoxin toxicity"},
{"Drug A": "Steroids", "Drug B": "Methotrexate", "Risk": "⚠️ Enhanced toxicity (liver, bone marrow suppression)"},
{"Drug A": "Steroids", "Drug B": "Cyclosporine", "Risk": "⚠️ Increased risk of neurotoxicity and immunosuppression"},


# Thrombolytics (Alteplase/tPA, Tenecteplase, Streptokinase, Urokinase)
{"Drug A": "Thrombolytics", "Drug B": "Anticoagulants (heparin, LMWH, warfarin, DOACs)", "Risk": "⚠️ Massive bleeding (GI, intracranial)"},
{"Drug A": "Thrombolytics", "Drug B": "Antiplatelets (aspirin, clopidogrel, prasugrel, ticagrelor, GP IIb/IIIa inhibitors)", "Risk": "⚠️ Synergistic bleeding risk"},
{"Drug A": "Thrombolytics", "Drug B": "NSAIDs (ibuprofen, naproxen, diclofenac)", "Risk": "⚠️ ↑ GI ulceration and bleeding"},
{"Drug A": "Thrombolytics", "Drug B": "Recent surgery/trauma/invasive procedures", "Risk": "⚠️ Catastrophic hemorrhage at procedural/trauma sites"},
{"Drug A": "Thrombolytics", "Drug B": "Uncontrolled hypertension", "Risk": "⚠️ ↑ Intracranial hemorrhage"},
{"Drug A": "Thrombolytics", "Drug B": "Intramuscular injections", "Risk": "⚠️ Deep hematoma and uncontrolled bleeding"},
{"Drug A": "Thrombolytics", "Drug B": "SSRIs/SNRIs", "Risk": "⚠️ Additive antiplatelet effect → ↑ bleeding"},
{"Drug A": "Thrombolytics", "Drug B": "High-dose penicillins/cephalosporins", "Risk": "⚠️ Platelet dysfunction/coagulation interference → ↑ bleeding"},

# Clopidogrel
{"Drug A": "Clopidogrel", "Drug B": "Proton pump inhibitors (omeprazole, esomeprazole)", "Risk": "⚠️ CYP2C19 inhibition → ↓ clopidogrel activation → treatment failure"},
{"Drug A": "Clopidogrel", "Drug B": "Anticoagulants (warfarin, heparin, DOACs)", "Risk": "⚠️ ↑ Major bleeding risk"},
{"Drug A": "Clopidogrel", "Drug B": "Other antiplatelet agents (aspirin, prasugrel, ticagrelor)", "Risk": "⚠️ Additive bleeding risk"},
{"Drug A": "Clopidogrel", "Drug B": "NSAIDs (ibuprofen, naproxen, indomethacin)", "Risk": "⚠️ ↑ GI bleeding and ulcer risk"},
{"Drug A": "Clopidogrel", "Drug B": "SSRIs/SNRIs (fluoxetine, sertraline, venlafaxine)", "Risk": "⚠️ Platelet inhibition potentiation → ↑ bleeding risk"},
{"Drug A": "Clopidogrel", "Drug B": "CYP3A4 inhibitors (ketoconazole, clarithromycin, ritonavir)", "Risk": "⚠️ Altered metabolism → variable effect (↑ toxicity or ↓ efficacy)"},
{"Drug A": "Clopidogrel", "Drug B": "CYP2C19 inducers (rifampin, carbamazepine, phenytoin)", "Risk": "⚠️ ↓ Clopidogrel effect → thrombosis risk"},

# Heparin
{"Drug A": "Heparin", "Drug B": "Antiplatelet agents (aspirin, clopidogrel, ticagrelor)", "Risk": "⚠️ Additive bleeding risk"},
{"Drug A": "Heparin", "Drug B": "Anticoagulants (warfarin, DOACs, fondaparinux)", "Risk": "⚠️ ↑ Severe bleeding risk"},
{"Drug A": "Heparin", "Drug B": "Thrombolytics (alteplase, streptokinase, tenecteplase)", "Risk": "⚠️ Life-threatening hemorrhage risk"},
{"Drug A": "Heparin", "Drug B": "NSAIDs (ibuprofen, naproxen, ketorolac)", "Risk": "⚠️ ↑ GI bleeding and ulcer risk"},
{"Drug A": "Heparin", "Drug B": "SSRIs/SNRIs (sertraline, fluoxetine, venlafaxine)", "Risk": "⚠️ Platelet dysfunction → ↑ bleeding risk"},
{"Drug A": "Heparin", "Drug B": "Digoxin", "Risk": "⚠️ Possible ↑ potassium retention → hyperkalemia"},
{"Drug A": "Heparin", "Drug B": "Potassium-sparing diuretics (spironolactone, amiloride)", "Risk": "⚠️ Additive risk of hyperkalemia"},
{"Drug A": "Heparin", "Drug B": "Nitroglycerin (IV infusion)", "Risk": "⚠️ ↓ Heparin efficacy → thrombosis risk"},

# Morphine
{"Drug A": "Morphine", "Drug B": "Benzodiazepines (diazepam, lorazepam, midazolam)", "Risk": "⚠️ Severe CNS depression, respiratory arrest"},
{"Drug A": "Morphine", "Drug B": "Alcohol", "Risk": "⚠️ Additive sedation, respiratory depression, hypotension"},
{"Drug A": "Morphine", "Drug B": "Other opioids (fentanyl, oxycodone, hydromorphone)", "Risk": "⚠️ ↑ Risk of fatal respiratory depression"},
{"Drug A": "Morphine", "Drug B": "MAO inhibitors (phenelzine, tranylcypromine)", "Risk": "⚠️ Serotonin syndrome, hyperpyrexia, seizures"},
{"Drug A": "Morphine", "Drug B": "SSRIs/SNRIs (fluoxetine, sertraline, venlafaxine)", "Risk": "⚠️ Risk of serotonin syndrome"},
{"Drug A": "Morphine", "Drug B": "Antihistamines (diphenhydramine, hydroxyzine)", "Risk": "⚠️ Additive sedation, confusion"},
{"Drug A": "Morphine", "Drug B": "Antipsychotics (haloperidol, olanzapine)", "Risk": "⚠️ ↑ Sedation, hypotension, respiratory depression"},
{"Drug A": "Morphine", "Drug B": "Muscle relaxants (cyclobenzaprine, baclofen)", "Risk": "⚠️ Potentiated CNS and respiratory depression"},
{"Drug A": "Morphine", "Drug B": "Tricyclic antidepressants (amitriptyline, imipramine)", "Risk": "⚠️ ↑ Risk of sedation, orthostatic hypotension"},

# Lidocaine
{"Drug A": "Lidocaine", "Drug B": "Beta-blockers (propranolol, metoprolol)", "Risk": "⚠️ Reduced lidocaine clearance → toxicity (CNS, arrhythmias)"},
{"Drug A": "Lidocaine", "Drug B": "Amiodarone", "Risk": "⚠️ Additive cardiac depression → severe bradycardia, AV block"},
{"Drug A": "Lidocaine", "Drug B": "Cimetidine", "Risk": "⚠️ Decreased hepatic clearance → lidocaine toxicity"},
{"Drug A": "Lidocaine", "Drug B": "Phenytoin", "Risk": "⚠️ Cardiac depression, additive CNS toxicity"},
{"Drug A": "Lidocaine", "Drug B": "Other local anesthetics (bupivacaine, prilocaine)", "Risk": "⚠️ Additive cardiotoxicity and neurotoxicity"},
{"Drug A": "Lidocaine", "Drug B": "Class I antiarrhythmics (quinidine, procainamide)", "Risk": "⚠️ Excessive myocardial depression, risk of arrhythmias"},
{"Drug A": "Lidocaine", "Drug B": "Strong CYP3A4 inhibitors (ketoconazole, clarithromycin)", "Risk": "⚠️ Increased plasma concentration → seizures, arrhythmias"},

# Magnesium
{"Drug A": "Magnesium", "Drug B": "Neuromuscular blocking agents (vecuronium, rocuronium)", "Risk": "⚠️ Enhanced neuromuscular blockade → prolonged paralysis"},
{"Drug A": "Magnesium", "Drug B": "Calcium channel blockers (verapamil, diltiazem, nifedipine)", "Risk": "⚠️ Additive hypotension, AV block, bradycardia"},
{"Drug A": "Magnesium", "Drug B": "Digoxin", "Risk": "⚠️ Altered cardiac conduction → AV block, arrhythmias"},
{"Drug A": "Magnesium", "Drug B": "CNS depressants (benzodiazepines, opioids, anesthetics)", "Risk": "⚠️ Additive CNS and respiratory depression"},
{"Drug A": "Magnesium", "Drug B": "Diuretics (loop and thiazides)", "Risk": "⚠️ Increased magnesium loss or electrolyte imbalance"},
{"Drug A": "Magnesium", "Drug B": "Aminoglycosides (gentamicin, tobramycin)", "Risk": "⚠️ Enhanced neuromuscular blockade, respiratory depression"},
{"Drug A": "Magnesium", "Drug B": "Lithium", "Risk": "⚠️ Increased lithium toxicity due to reduced renal clearance"},

# Long-term anticoagulation
{"Drug A": "Warfarin", "Drug B": "NSAIDs (ibuprofen, naproxen)", "Risk": "⚠️ Increased risk of GI bleeding and ulcers"},
{"Drug A": "Warfarin", "Drug B": "Antibiotics (metronidazole, trimethoprim-sulfamethoxazole, macrolides)", "Risk": "⚠️ Increased INR, severe bleeding risk"},
{"Drug A": "Warfarin", "Drug B": "Antifungals (fluconazole, ketoconazole)", "Risk": "⚠️ Potentiated anticoagulant effect → bleeding"},
{"Drug A": "Warfarin", "Drug B": "Amiodarone", "Risk": "⚠️ Increased warfarin effect → bleeding"},
{"Drug A": "Warfarin", "Drug B": "Antiepileptics (phenytoin, carbamazepine)", "Risk": "⚠️ Variable effect on INR (increase or decrease)"},
{"Drug A": "Warfarin", "Drug B": "Herbal supplements (ginkgo, garlic, St. John’s wort)", "Risk": "⚠️ Increased bleeding (ginkgo, garlic) or decreased anticoagulant effect (St. John’s wort)"},

{"Drug A": "DOACs (apixaban, rivaroxaban, dabigatran)", "Drug B": "P-gp/CYP3A4 inhibitors (ketoconazole, ritonavir, clarithromycin)", "Risk": "⚠️ Increased DOAC levels → major bleeding"},
{"Drug A": "DOACs (apixaban, rivaroxaban, dabigatran)", "Drug B": "P-gp/CYP3A4 inducers (rifampin, carbamazepine, phenytoin)", "Risk": "⚠️ Decreased DOAC levels → thrombosis risk"},
{"Drug A": "DOACs (apixaban, rivaroxaban, dabigatran)", "Drug B": "Other anticoagulants (heparin, warfarin)", "Risk": "⚠️ Additive bleeding risk"},
{"Drug A": "DOACs (apixaban, rivaroxaban, dabigatran)", "Drug B": "Antiplatelet drugs (aspirin, clopidogrel, ticagrelor)", "Risk": "⚠️ Increased risk of major bleeding"},

# Flecainide
{"Drug A": "Flecainide", "Drug B": "Amiodarone", "Risk": "⚠️ Increased plasma levels of flecainide → QT prolongation, proarrhythmia"},
{"Drug A": "Flecainide", "Drug B": "Digoxin", "Risk": "⚠️ Increased digoxin levels → AV block, bradycardia"},
{"Drug A": "Flecainide", "Drug B": "Beta-blockers (metoprolol, propranolol)", "Risk": "⚠️ Additive negative inotropy and bradycardia"},
{"Drug A": "Flecainide", "Drug B": "Calcium channel blockers (verapamil, diltiazem)", "Risk": "⚠️ Additive depressant effect on AV node → severe bradycardia, AV block"},
{"Drug A": "Flecainide", "Drug B": "CYP2D6 inhibitors (fluoxetine, paroxetine, quinidine)", "Risk": "⚠️ Increased flecainide plasma levels → proarrhythmia"},
{"Drug A": "Flecainide", "Drug B": "Other QT-prolonging drugs (macrolides, fluoroquinolones, antipsychotics)", "Risk": "⚠️ Increased risk of torsades de pointes"},

# Fludrocortisone
{"Drug A": "Fludrocortisone", "Drug B": "Diuretics (furosemide, hydrochlorothiazide)", "Risk": "⚠️ Additive hypokalemia → arrhythmias"},
{"Drug A": "Fludrocortisone", "Drug B": "Digoxin", "Risk": "⚠️ Increased risk of digoxin toxicity due to hypokalemia → arrhythmias"},
{"Drug A": "Fludrocortisone", "Drug B": "Warfarin", "Risk": "⚠️ Reduced anticoagulant effect of warfarin"},
{"Drug A": "Fludrocortisone", "Drug B": "NSAIDs (ibuprofen, naproxen, indomethacin)", "Risk": "⚠️ Increased risk of GI bleeding and fluid retention"},
{"Drug A": "Fludrocortisone", "Drug B": "Antihypertensives (ACE inhibitors, ARBs, beta-blockers)", "Risk": "⚠️ Reduced antihypertensive efficacy due to sodium and water retention"},
{"Drug A": "Fludrocortisone", "Drug B": "Amphotericin B", "Risk": "⚠️ Severe hypokalemia → arrhythmias, muscle weakness"},
{"Drug A": "Fludrocortisone", "Drug B": "Insulin or oral hypoglycemics", "Risk": "⚠️ May reduce efficacy → hyperglycemia"},

# Midodrine
{"Drug A": "Midodrine", "Drug B": "MAO inhibitors (phenelzine, tranylcypromine)", "Risk": "⚠️ Severe hypertension, hypertensive crisis"},
{"Drug A": "Midodrine", "Drug B": "Alpha-adrenergic agonists (phenylephrine, pseudoephedrine)", "Risk": "⚠️ Excessive vasoconstriction, hypertension"},
{"Drug A": "Midodrine", "Drug B": "Beta-blockers (propranolol, metoprolol)", "Risk": "⚠️ Reflex bradycardia, conduction abnormalities"},
{"Drug A": "Midodrine", "Drug B": "Digoxin", "Risk": "⚠️ Increased risk of bradycardia, AV block"},
{"Drug A": "Midodrine", "Drug B": "Fludrocortisone", "Risk": "⚠️ Increased risk of supine hypertension"},
{"Drug A": "Midodrine", "Drug B": "Ergot derivatives (ergotamine)", "Risk": "⚠️ Severe vasoconstriction, ischemia"},
{"Drug A": "Midodrine", "Drug B": "Tricyclic antidepressants (amitriptyline, imipramine)", "Risk": "⚠️ Potentiated pressor response, arrhythmias"},

# Vasopressors (in ICU)

{"Drug A": "Norepinephrine", "Drug B": "MAO inhibitors (phenelzine, tranylcypromine)", "Risk": "⚠️ Hypertensive crisis, arrhythmias"},
{"Drug A": "Norepinephrine", "Drug B": "Tricyclic antidepressants (amitriptyline, imipramine)", "Risk": "⚠️ Potentiated pressor response, severe hypertension"},
{"Drug A": "Norepinephrine", "Drug B": "Halogenated anesthetics (halothane, isoflurane)", "Risk": "⚠️ Increased risk of ventricular arrhythmias"},
{"Drug A": "Norepinephrine", "Drug B": "Ergot alkaloids (ergotamine)", "Risk": "⚠️ Excessive vasoconstriction, ischemia"},

{"Drug A": "Epinephrine", "Drug B": "Beta-blockers (propranolol, atenolol)", "Risk": "⚠️ Severe hypertension due to unopposed alpha activity, bradycardia"},
{"Drug A": "Epinephrine", "Drug B": "Non-selective MAO inhibitors", "Risk": "⚠️ Hypertensive crisis"},
{"Drug A": "Epinephrine", "Drug B": "Tricyclic antidepressants", "Risk": "⚠️ Potentiated pressor effect, arrhythmias"},
{"Drug A": "Epinephrine", "Drug B": "Inhaled anesthetics (halothane, enflurane)", "Risk": "⚠️ Increased risk of ventricular fibrillation"},

{"Drug A": "Dopamine", "Drug B": "MAO inhibitors", "Risk": "⚠️ Hypertensive crisis, arrhythmias"},
{"Drug A": "Dopamine", "Drug B": "Tricyclic antidepressants", "Risk": "⚠️ Potentiated inotropic and chronotropic effects"},
{"Drug A": "Dopamine", "Drug B": "Halogenated anesthetics", "Risk": "⚠️ Increased risk of arrhythmias"},
{"Drug A": "Dopamine", "Drug B": "Ergot derivatives", "Risk": "⚠️ Excessive vasoconstriction, ischemia"},

{"Drug A": "Phenylephrine", "Drug B": "MAO inhibitors", "Risk": "⚠️ Hypertensive crisis"},
{"Drug A": "Phenylephrine", "Drug B": "Tricyclic antidepressants", "Risk": "⚠️ Potentiated vasopressor effect"},
{"Drug A": "Phenylephrine", "Drug B": "Ergot alkaloids", "Risk": "⚠️ Severe vasoconstriction, ischemia"},
{"Drug A": "Phenylephrine", "Drug B": "Oxytocics (ergometrine, oxytocin)", "Risk": "⚠️ Additive hypertension, arrhythmias"},


# ➕ Adenosine Dangerous Interactions
{"Drug A": "Adenosine", "Drug B": "Dipyridamole", "Risk": "⚠️ Potentiates adenosine effect → severe/prolonged AV block, hypotension"},
{"Drug A": "Adenosine", "Drug B": "Methylxanthines (Caffeine, Theophylline, Aminophylline)", "Risk": "⚠️ Antagonize adenosine → reduced efficacy"},
{"Drug A": "Adenosine", "Drug B": "Carbamazepine", "Risk": "⚠️ Enhanced AV nodal depression → high risk of heart block"},
{"Drug A": "Adenosine", "Drug B": "Digoxin or Verapamil", "Risk": "⚠️ Additive AV nodal suppression → risk of complete heart block or severe bradycardia"},



# ➕ ARNI (Sacubitril/Valsartan) Dangerous Interactions
{"Drug A": "ARNI (Sacubitril/Valsartan)", "Drug B": "ACE inhibitors (within 36h)", "Risk": "⚠️ High risk of angioedema – must stop ACEI at least 36h before starting ARNI"},
{"Drug A": "ARNI (Sacubitril/Valsartan)", "Drug B": "Aliskiren (especially in diabetics)", "Risk": "⚠️ Severe hyperkalemia, hypotension, acute kidney injury"},
{"Drug A": "ARNI (Sacubitril/Valsartan)", "Drug B": "Potassium-sparing diuretics (Spironolactone, Eplerenone, Amiloride) or K+ supplements", "Risk": "⚠️ Dangerous hyperkalemia → arrhythmias"},
{"Drug A": "ARNI (Sacubitril/Valsartan)", "Drug B": "NSAIDs", "Risk": "⚠️ Renal failure, ↓ antihypertensive effect"},
{"Drug A": "ARNI (Sacubitril/Valsartan)", "Drug B": "Lithium", "Risk": "⚠️ ↓ Lithium clearance → lithium toxicity"},

# ➕ ARBs Dangerous Interactions
{"Drug A": "ARBs", "Drug B": "ACE inhibitors / ARNI (Sacubitril-Valsartan)", "Risk": "⚠️ Severe hyperkalemia, renal failure, hypotension"},
{"Drug A": "ARBs", "Drug B": "Potassium-sparing diuretics (Spironolactone, Eplerenone, Amiloride) or K+ supplements", "Risk": "⚠️ Dangerous hyperkalemia → arrhythmias"},
{"Drug A": "ARBs", "Drug B": "NSAIDs (Ibuprofen, Naproxen, Diclofenac)", "Risk": "⚠️ Acute kidney injury, reduced antihypertensive effect"},
{"Drug A": "ARBs", "Drug B": "Lithium", "Risk": "⚠️ ↓ Lithium clearance → lithium toxicity"},
{"Drug A": "ARBs", "Drug B": "Aliskiren (especially in diabetics)", "Risk": "⚠️ Hyperkalemia, renal failure, hypotension"},

# ➕ Statins Dangerous Interactions
{"Drug A": "Statins (Simvastatin, Atorvastatin, Lovastatin)", "Drug B": "Strong CYP3A4 inhibitors (Ketoconazole, Itraconazole, Clarithromycin, Ritonavir, Grapefruit juice)", "Risk": "⚠️ ↑ Statin levels → severe myopathy, rhabdomyolysis"},
{"Drug A": "Statins", "Drug B": "Fibrates (Gemfibrozil > Fenofibrate)", "Risk": "⚠️ Additive muscle toxicity → rhabdomyolysis"},
{"Drug A": "Statins", "Drug B": "Warfarin", "Risk": "⚠️ ↑ INR → bleeding risk"},
{"Drug A": "Statins", "Drug B": "Cyclosporine / Tacrolimus", "Risk": "⚠️ ↑ Statin concentration → myopathy"},
{"Drug A": "Statins", "Drug B": "Amiodarone", "Risk": "⚠️ ↑ Risk of myopathy (esp. with Simvastatin)"},
{"Drug A": "Statins", "Drug B": "Verapamil / Diltiazem", "Risk": "⚠️ CYP3A4 inhibition → ↑ Statin levels → muscle toxicity"},
{"Drug A": "Statins", "Drug B": "Niacin (high-dose)", "Risk": "⚠️ Additive risk of muscle injury"},
{"Drug A": "Statins", "Drug B": "Colchicine", "Risk": "⚠️ ↑ Risk of rhabdomyolysis"},
{"Drug A": "Statins", "Drug B": "Macrolides (Erythromycin, Clarithromycin)", "Risk": "⚠️ CYP3A4 inhibition → ↑ Statin toxicity"},
{"Drug A": "Statins", "Drug B": "HIV protease inhibitors", "Risk": "⚠️ Strong CYP3A4 inhibition → ↑ Statin levels → rhabdomyolysis"},

    # ➕ Nitroglycerin Interactions
    {"Drug A": "Nitroglycerin", "Drug B": "Sildenafil", "Risk": "⚠️ Severe hypotension, risk of death"},
    {"Drug A": "Nitroglycerin", "Drug B": "Tadalafil", "Risk": "⚠️ Severe hypotension"},
    {"Drug A": "Nitroglycerin", "Drug B": "Vardenafil", "Risk": "⚠️ Severe hypotension"},
    {"Drug A": "Nitroglycerin", "Drug B": "Alcohol", "Risk": "⚠️ Increased vasodilation and hypotension"},
    {"Drug A": "Nitroglycerin", "Drug B": "Other antihypertensives", "Risk": "⚠️ Additive hypotensive effects"},

    # ➕ Beta-blocker Interactions
    {"Drug A": "Beta-blockers", "Drug B": "Verapamil", "Risk": "⚠️ Severe bradycardia, AV block, heart failure"},
    {"Drug A": "Beta-blockers", "Drug B": "Diltiazem", "Risk": "⚠️ Bradycardia and conduction disturbances"},
    {"Drug A": "Beta-blockers", "Drug B": "Insulin", "Risk": "⚠️ Masked hypoglycemia symptoms"},
    {"Drug A": "Beta-blockers", "Drug B": "Clonidine", "Risk": "⚠️ Rebound hypertension if clonidine is stopped abruptly"},
    {"Drug A": "Beta-blockers", "Drug B": "Amiodarone", "Risk": "⚠️ Risk of bradycardia and heart block"},
    {"Drug A": "Beta-blockers", "Drug B": "Reserpine", "Risk": "⚠️ Excessive bradycardia and hypotension"},

    # ➕ Calcium Channel Blocker Interactions
    {"Drug A": "Calcium channel blockers", "Drug B": "Beta-blockers", "Risk": "⚠️ Bradycardia and AV block (especially Verapamil/Diltiazem)"},
    {"Drug A": "Calcium channel blockers", "Drug B": "Digoxin", "Risk": "⚠️ Increased digoxin levels (Verapamil)"},
    {"Drug A": "Calcium channel blockers", "Drug B": "Amiodarone", "Risk": "⚠️ Additive effects on AV conduction"},
    {"Drug A": "Calcium channel blockers", "Drug B": "Grapefruit juice", "Risk": "⚠️ Increases drug levels – risk of hypotension, bradycardia"},
    {"Drug A": "Calcium channel blockers", "Drug B": "CYP3A4 inhibitors (e.g., macrolides, antifungals)", "Risk": "⚠️ Increased plasma concentration → toxicity"},

    # ➕ ACE Inhibitor Interactions
    {"Drug A": "ACE inhibitors", "Drug B": "Potassium-sparing diuretics", "Risk": "⚠️ Severe hyperkalemia"},
    {"Drug A": "ACE inhibitors", "Drug B": "NSAIDs", "Risk": "⚠️ Renal impairment, especially in elderly or dehydrated"},
    {"Drug A": "ACE inhibitors", "Drug B": "Lithium", "Risk": "⚠️ Increased lithium levels"},
    {"Drug A": "ACE inhibitors", "Drug B": "Aliskiren", "Risk": "⚠️ Risk of hypotension, hyperkalemia, and renal dysfunction"},
    {"Drug A": "ACE inhibitors", "Drug B": "Diuretics", "Risk": "⚠️ First-dose hypotension, especially with volume depletion"},

    # ➕ ARB (ARA2) Interactions
    {"Drug A": "ARBs", "Drug B": "Potassium supplements", "Risk": "⚠️ Severe hyperkalemia"},
    {"Drug A": "ARBs", "Drug B": "NSAIDs", "Risk": "⚠️ Risk of acute kidney injury, especially in elderly"},
    {"Drug A": "ARBs", "Drug B": "Lithium", "Risk": "⚠️ Increased serum lithium levels and toxicity"},
    {"Drug A": "ARBs", "Drug B": "Aliskiren", "Risk": "⚠️ Contraindicated in diabetics – risk of renal failure, hypotension"},
    {"Drug A": "ARBs", "Drug B": "Diuretics", "Risk": "⚠️ First-dose hypotension in volume-depleted patients"},
    # ➕ Iron Supplement Interactions
    {"Drug A": "Iron supplements", "Drug B": "Tetracyclines", "Risk": "⚠️ Reduced absorption of both iron and antibiotic"},
    {"Drug A": "Iron supplements", "Drug B": "Quinolones (e.g. ciprofloxacin)", "Risk": "⚠️ Decreased antibiotic efficacy"},
    {"Drug A": "Iron supplements", "Drug B": "Levothyroxine", "Risk": "⚠️ Reduced levothyroxine absorption – separate by 4h"},
    {"Drug A": "Iron supplements", "Drug B": "Antacids", "Risk": "⚠️ Reduced iron absorption – avoid co-administration"},
    {"Drug A": "Iron supplements", "Drug B": "Calcium supplements", "Risk": "⚠️ Compete for absorption – take apart"},
    {"Drug A": "Iron supplements", "Drug B": "Methyldopa", "Risk": "⚠️ Reduced antihypertensive efficacy"},
    {"Drug A": "Iron supplements", "Drug B": "Penicillamine", "Risk": "⚠️ Chelation – reduced drug activity"},
    {"Drug A": "Iron supplements", "Drug B": "Chloramphenicol", "Risk": "⚠️ Interferes with hematologic response to iron"},
    # ➕ Vitamin B12 Interactions
    {"Drug A": "Vitamin B12", "Drug B": "Metformin", "Risk": "⚠️ Reduced B12 absorption → risk of deficiency"},
    {"Drug A": "Vitamin B12", "Drug B": "Proton pump inhibitors (PPIs)", "Risk": "⚠️ Long-term use may ↓ B12 absorption"},
    {"Drug A": "Vitamin B12", "Drug B": "H2 receptor antagonists", "Risk": "⚠️ Reduced B12 absorption (long-term use)"},
    {"Drug A": "Vitamin B12", "Drug B": "Chloramphenicol", "Risk": "⚠️ May antagonize hematologic response to B12"},
    {"Drug A": "Vitamin B12", "Drug B": "Colchicine", "Risk": "⚠️ Impairs B12 absorption"},
    {"Drug A": "Vitamin B12", "Drug B": "Neomycin", "Risk": "⚠️ Reduced B12 absorption"},
    {"Drug A": "Vitamin B12", "Drug B": "Nitrous oxide", "Risk": "⚠️ Irreversible B12 inactivation → neurologic damage"},
    # ➕ Erythropoietin Interactions
    {"Drug A": "Erythropoietin", "Drug B": "Cyclosporine", "Risk": "⚠️ Increased blood levels of cyclosporine → monitor levels"},
    {"Drug A": "Erythropoietin", "Drug B": "Iron deficiency", "Risk": "⚠️ Reduced efficacy of EPO if iron stores are low"},
    {"Drug A": "Erythropoietin", "Drug B": "Androgens", "Risk": "⚠️ Additive erythropoiesis → risk of polycythemia"},
    {"Drug A": "Erythropoietin", "Drug B": "Antihypertensives", "Risk": "⚠️ May increase blood pressure → monitor BP"},
    {"Drug A": "Erythropoietin", "Drug B": "Thalidomide", "Risk": "⚠️ Risk of thromboembolism when combined"},
    {"Drug A": "Erythropoietin", "Drug B": "Estrogens / contraceptives", "Risk": "⚠️ Increased thrombotic risk"},
    # ➕ Antiarrhythmic Drug Interactions
    # Amiodarone
    {"Drug A": "Amiodarone", "Drug B": "Warfarin", "Risk": "⚠️ Increases INR – risk of bleeding"},
    {"Drug A": "Amiodarone", "Drug B": "Digoxin", "Risk": "⚠️ Increases digoxin levels – risk of toxicity"},
    {"Drug A": "Amiodarone", "Drug B": "Simvastatin", "Risk": "⚠️ Risk of myopathy/rhabdomyolysis"},
    {"Drug A": "Amiodarone", "Drug B": "Beta-blockers", "Risk": "⚠️ Additive bradycardia and AV block"},
    {"Drug A": "Amiodarone", "Drug B": "Calcium channel blockers", "Risk": "⚠️ Additive effect on cardiac conduction"},
    {"Drug A": "Amiodarone", "Drug B": "Phenytoin", "Risk": "⚠️ Increased phenytoin levels – toxicity"},
    {"Drug A": "Amiodarone", "Drug B": "Cyclosporine", "Risk": "⚠️ Increased cyclosporine levels"},
    
    # Class I (e.g., Flecainide, Quinidine)
    {"Drug A": "Flecainide", "Drug B": "Digoxin", "Risk": "⚠️ Digoxin toxicity risk"},
    {"Drug A": "Flecainide", "Drug B": "Amiodarone", "Risk": "⚠️ Increased risk of QT prolongation"},
    {"Drug A": "Quinidine", "Drug B": "Warfarin", "Risk": "⚠️ Increases INR"},
    {"Drug A": "Quinidine", "Drug B": "Macrolides", "Risk": "⚠️ QT prolongation → Torsades de pointes"},

    # Class III (e.g., Sotalol, Dofetilide)
    {"Drug A": "Sotalol", "Drug B": "Other QT-prolonging drugs", "Risk": "⚠️ Torsades de pointes risk"},
    {"Drug A": "Sotalol", "Drug B": "Diuretics", "Risk": "⚠️ Hypokalemia → increased arrhythmia risk"},
    
    # Digoxin (cardiac glycoside)
    {"Drug A": "Digoxin", "Drug B": "Loop or thiazide diuretics", "Risk": "⚠️ Hypokalemia → ↑ Digoxin toxicity"},
    {"Drug A": "Digoxin", "Drug B": "Verapamil", "Risk": "⚠️ Increases digoxin levels and slows AV conduction"},
    {"Drug A": "Digoxin", "Drug B": "Amiodarone", "Risk": "⚠️ ↑ Plasma digoxin concentration"},
    {"Drug A": "Digoxin", "Drug B": "Macrolides", "Risk": "⚠️ ↑ Digoxin absorption → toxicity"},

    # Other interactions
    {"Drug A": "Antiarrhythmics", "Drug B": "CYP3A4 inhibitors", "Risk": "⚠️ ↑ Plasma levels → arrhythmia/toxicity"},
    {"Drug A": "Antiarrhythmics", "Drug B": "QT-prolonging drugs (e.g., fluoroquinolones, antipsychotics)", "Risk": "⚠️ Torsades de pointes"},
# ➕ Anticoagulant Interactions
    # Warfarin (AVK)
    {"Drug A": "Warfarin", "Drug B": "Aspirin", "Risk": "⚠️ Increased bleeding risk"},
    {"Drug A": "Warfarin", "Drug B": "NSAIDs", "Risk": "⚠️ GI bleeding, ulcer risk"},
    {"Drug A": "Warfarin", "Drug B": "Amiodarone", "Risk": "⚠️ Potentiates anticoagulant effect → ↑ INR"},
    {"Drug A": "Warfarin", "Drug B": "Macrolides", "Risk": "⚠️ ↑ INR → bleeding"},
    {"Drug A": "Warfarin", "Drug B": "Fluconazole", "Risk": "⚠️ CYP2C9 inhibition → ↑ INR"},
    {"Drug A": "Warfarin", "Drug B": "Metronidazole", "Risk": "⚠️ ↑ INR and bleeding risk"},
    {"Drug A": "Warfarin", "Drug B": "Phenytoin", "Risk": "⚠️ Variable INR, bleeding/toxicity"},
    {"Drug A": "Warfarin", "Drug B": "Ciprofloxacin", "Risk": "⚠️ ↑ INR and bleeding"},
    {"Drug A": "Warfarin", "Drug B": "SSRIs", "Risk": "⚠️ Additive bleeding effect"},


{"Drug A": "Warfarin", "Drug B": "NSAIDs / Aspirin / Antiplatelets (Clopidogrel, Ticagrelor)", "Risk": "⚠️ Strong ↑ bleeding risk (GI, intracranial)"},
{"Drug A": "Warfarin", "Drug B": "Antibiotics (Macrolides, Metronidazole, TMP-SMX)", "Risk": "⚠️ CYP inhibition → ↑ INR, major bleeding"},
{"Drug A": "Warfarin", "Drug B": "Antifungals (Azoles)", "Risk": "⚠️ CYP2C9 inhibition → ↑ INR, severe hemorrhage"},
{"Drug A": "Warfarin", "Drug B": "Amiodarone", "Risk": "⚠️ ↑ INR → bleeding risk"},
{"Drug A": "Warfarin", "Drug B": "Rifampin / Carbamazepine / Phenytoin", "Risk": "⚠️ CYP induction → ↓ INR, thrombosis risk"},
{"Drug A": "Warfarin", "Drug B": "Herbal drugs (St John’s Wort, Ginkgo, Garlic, Ginseng)", "Risk": "⚠️ Alter INR → ↑ bleeding or ↓ efficacy"},

# DOACs (Apixaban, Rivaroxaban, Dabigatran, Edoxaban)
{"Drug A": "DOACs", "Drug B": "Strong CYP3A4/P-gp inhibitors (Ketoconazole, Itraconazole, Ritonavir, Clarithromycin)", "Risk": "⚠️ ↑ DOAC levels → major bleeding"},
{"Drug A": "DOACs", "Drug B": "Strong CYP3A4/P-gp inducers (Rifampin, Carbamazepine, Phenytoin, St John’s Wort)", "Risk": "⚠️ ↓ DOAC levels → thrombosis"},
{"Drug A": "Dabigatran", "Drug B": "P-gp inhibitors (Verapamil, Amiodarone, Quinidine)", "Risk": "⚠️ ↑ Dabigatran levels → bleeding"},
{"Drug A": "DOACs", "Drug B": "Other anticoagulants or antiplatelets", "Risk": "⚠️ Additive bleeding risk"},
{"Drug A": "DOACs", "Drug B": "NSAIDs", "Risk": "⚠️ ↑ GI bleeding risk"},

    # Heparins (UFH, LMWH)
    {"Drug A": "Heparin", "Drug B": "Aspirin", "Risk": "⚠️ Increased bleeding risk"},
    {"Drug A": "Heparin", "Drug B": "Clopidogrel", "Risk": "⚠️ Major bleeding risk"},
    {"Drug A": "Heparin", "Drug B": "NSAIDs", "Risk": "⚠️ GI bleeding risk"},

    # DOACs (Apixaban, Rivaroxaban, Dabigatran…)
    {"Drug A": "Dabigatran", "Drug B": "P-gp inhibitors (e.g., Verapamil, Amiodarone)", "Risk": "⚠️ ↑ Dabigatran levels → bleeding"},
    {"Drug A": "Rivaroxaban", "Drug B": "Azole antifungals", "Risk": "⚠️ CYP3A4/P-gp inhibition → ↑ bleeding"},
    {"Drug A": "Apixaban", "Drug B": "Ritonavir", "Risk": "⚠️ ↑ Apixaban exposure → hemorrhage"},
    {"Drug A": "All DOACs", "Drug B": "NSAIDs", "Risk": "⚠️ ↑ GI bleeding risk"},
    {"Drug A": "All DOACs", "Drug B": "SSRIs/SNRIs", "Risk": "⚠️ ↑ Bleeding risk"},
    {"Drug A": "All DOACs", "Drug B": "Antiplatelets", "Risk": "⚠️ Additive bleeding effect"},

    # Statins (Atorvastatin, Simvastatin, Rosuvastatin…)
{"Drug A": "Statins", "Drug B": "Macrolides (Clarithromycin, Erythromycin)", "Risk": "⚠️ CYP3A4 inhibition → ↑ statin levels → rhabdomyolysis risk"},
{"Drug A": "Statins", "Drug B": "Azole antifungals", "Risk": "⚠️ ↑ Statin concentration → hepatotoxicity, muscle toxicity"},
{"Drug A": "Statins", "Drug B": "Warfarin", "Risk": "⚠️ Potentiates anticoagulant effect → bleeding"},
{"Drug A": "Statins", "Drug B": "Grapefruit juice", "Risk": "⚠️ CYP3A4 inhibition → ↑ statin exposure"},
{"Drug A": "Statins", "Drug B": "Fibrates (Gemfibrozil)", "Risk": "⚠️ ↑ Risk of rhabdomyolysis and myopathy"},
# ➕ Isoproterenol Dangerous Interactions
{"Drug A": "Isoproterenol", "Drug B": "Non-selective beta-blockers (e.g. propranolol)", "Risk": "⚠️ Antagonism → loss of effect; risk of severe hypotension, bronchospasm"},
{"Drug A": "Isoproterenol", "Drug B": "MAO inhibitors (e.g. phenelzine, tranylcypromine)", "Risk": "⚠️ Hypertensive crisis, arrhythmias due to exaggerated catecholamine response"},
{"Drug A": "Isoproterenol", "Drug B": "Tricyclic antidepressants", "Risk": "⚠️ Potentiated cardiac stimulation → tachyarrhythmias, severe hypertension"},
{"Drug A": "Isoproterenol", "Drug B": "Halogenated anesthetics (e.g. halothane, isoflurane)", "Risk": "⚠️ Increased myocardial sensitivity → ventricular arrhythmias"},
{"Drug A": "Isoproterenol", "Drug B": "Digitalis (Digoxin)", "Risk": "⚠️ Increased risk of serious arrhythmias"},

# PCI (Angioplasty with stenting)
{"Drug A": "PCI", "Drug B": "Dual antiplatelet therapy (Aspirin + Clopidogrel)", "Risk": "⚠️ Required post-PCI → bleeding risk"},
{"Drug A": "PCI", "Drug B": "Anticoagulants (Warfarin, DOACs)", "Risk": "⚠️ ↑ Bleeding risk during/after procedure"},
{"Drug A": "PCI", "Drug B": "NSAIDs", "Risk": "⚠️ Contraindicated due to bleeding risk post-stent"},

# CABG (Coronary Artery Bypass Grafting)
{"Drug A": "CABG", "Drug B": "Antiplatelets (Aspirin, Clopidogrel)", "Risk": "⚠️ Perioperative bleeding risk"},
{"Drug A": "CABG", "Drug B": "Anticoagulants", "Risk": "⚠️ ↑ Surgical bleeding risk"},
{"Drug A": "CABG", "Drug B": "NSAIDs", "Risk": "⚠️ Contraindicated → impaired healing, bleeding"},


# ➕ Diuretics Dangerous Interactions
{"Drug A": "Loop/Thiazide Diuretics", "Drug B": "Digoxin", "Risk": "⚠️ Hypokalemia from diuretics → ↑ Digoxin toxicity (arrhythmias)"},
{"Drug A": "Loop/Thiazide Diuretics", "Drug B": "Antiarrhythmics (Sotalol, Amiodarone, Dofetilide)", "Risk": "⚠️ Hypokalemia → additive QT prolongation, torsades de pointes"},
{"Drug A": "Diuretics", "Drug B": "Lithium", "Risk": "⚠️ ↓ Lithium clearance → lithium toxicity"},
{"Drug A": "Diuretics", "Drug B": "NSAIDs", "Risk": "⚠️ Reduced diuretic effect + risk of acute kidney injury"},
{"Drug A": "Loop Diuretics (Furosemide, Bumetanide)", "Drug B": "Aminoglycosides (Gentamicin, Tobramycin)", "Risk": "⚠️ Additive ototoxicity and nephrotoxicity"},
{"Drug A": "Potassium-sparing Diuretics (Spironolactone, Amiloride, Eplerenone)", "Drug B": "ACE inhibitors / ARBs / ARNI (Sacubitril/Valsartan)", "Risk": "⚠️ Severe hyperkalemia → arrhythmias"},
{"Drug A": "Potassium-sparing Diuretics", "Drug B": "Potassium supplements", "Risk": "⚠️ Dangerous hyperkalemia"},

# ➕ Anticoagulants Dangerous Interactions
# Warfarin
# ➕ Aldosterone Antagonists (Spironolactone, Eplerenone) Dangerous Interactions
{"Drug A": "Aldosterone antagonists", "Drug B": "ACE inhibitors / ARBs / ARNI (Sacubitril/Valsartan)", "Risk": "⚠️ Severe hyperkalemia → arrhythmias, cardiac arrest"},
{"Drug A": "Aldosterone antagonists", "Drug B": "Potassium supplements", "Risk": "⚠️ Dangerous hyperkalemia"},
{"Drug A": "Spironolactone", "Drug B": "Digoxin", "Risk": "⚠️ ↑ Digoxin levels → toxicity"},
{"Drug A": "Eplerenone", "Drug B": "Strong CYP3A4 inhibitors (Ketoconazole, Clarithromycin, Ritonavir)", "Risk": "⚠️ ↑ Eplerenone levels → hyperkalemia"},

# ➕ SGLT2 Inhibitors (Dapagliflozin, Empagliflozin, Canagliflozin) Dangerous Interactions
{"Drug A": "SGLT2 inhibitors", "Drug B": "Loop/Thiazide diuretics", "Risk": "⚠️ Additive diuresis → hypotension, dehydration"},
{"Drug A": "SGLT2 inhibitors", "Drug B": "Insulin / Sulfonylureas", "Risk": "⚠️ Additive hypoglycemia"},
{"Drug A": "SGLT2 inhibitors", "Drug B": "RAAS blockers (ACEI, ARBs, ARNI (Sacubitril/Valsartan))", "Risk": "⚠️ Risk of acute kidney injury"},
{"Drug A": "SGLT2 inhibitors", "Drug B": "Digoxin (esp. with Canagliflozin)", "Risk": "⚠️ ↑ Digoxin levels → toxicity"},
{"Drug A": "SGLT2 inhibitors", "Drug B": "Alcohol / Ketogenic diet", "Risk": "⚠️ Euglycemic ketoacidosis risk"},

# ➕ Hydralazine with Nitrates Dangerous Interactions
{"Drug A": "Hydralazine + Nitrates", "Drug B": "PDE-5 inhibitors (Sildenafil, Tadalafil, Vardenafil)", "Risk": "⚠️ Severe hypotension, shock"},
{"Drug A": "Hydralazine + Nitrates", "Drug B": "Other antihypertensives", "Risk": "⚠️ Additive hypotension, syncope"},
{"Drug A": "Hydralazine", "Drug B": "MAO inhibitors", "Risk": "⚠️ Excessive hypotension, tachycardia"},
{"Drug A": "Hydralazine", "Drug B": "Other antihypertensives", "Risk": "⚠️ Additive hypotension"},
{"Drug A": "Hydralazine", "Drug B": "Beta-blockers", "Risk": "⚠️ May blunt reflex tachycardia control"},

# ICD (Implantable Cardioverter-Defibrillator)
{"Drug A": "ICD", "Drug B": "Electromagnetic devices (MRI, magnets)", "Risk": "⚠️ Device malfunction"},
{"Drug A": "ICD", "Drug B": "Amiodarone", "Risk": "⚠️ Can alter defibrillation threshold"},
{"Drug A": "ICD", "Drug B": "Sotalol", "Risk": "⚠️ May potentiate arrhythmia suppression, adjust device settings"},

# Blood transfusion
{"Drug A": "Blood transfusion", "Drug B": "ACE inhibitors", "Risk": "⚠️ Risk of hypotension during transfusion"},
{"Drug A": "Blood transfusion", "Drug B": "Calcium-containing solutions (e.g., Ringer's lactate)", "Risk": "⚠️ Precipitation risk with citrated blood"},
{"Drug A": "Blood transfusion", "Drug B": "Diuretics", "Risk": "⚠️ Volume overload vs. diuresis balance"},

# Sotalol
{"Drug A": "Sotalol", "Drug B": "Beta-blockers", "Risk": "⚠️ Additive bradycardia, hypotension"},
{"Drug A": "Sotalol", "Drug B": "Verapamil/Diltiazem", "Risk": "⚠️ Severe bradycardia, AV block"},
{"Drug A": "Sotalol", "Drug B": "Other QT-prolonging drugs (Macrolides, Fluoroquinolones, Antipsychotics, SSRIs, Amiodarone, Dofetilide)", "Risk": "⚠️ Additive QT prolongation → torsades de pointes, sudden death"},
{"Drug A": "Sotalol", "Drug B": "Loop/Thiazide diuretics (Hypokalemia-inducing)", "Risk": "⚠️ Low K+/Mg++ increases torsades risk"},
{"Drug A": "Sotalol", "Drug B": "Clonidine (and its withdrawal)", "Risk": "⚠️ Additive bradycardia / rebound hypertension on withdrawal"},
{"Drug A": "Sotalol", "Drug B": "Digoxin", "Risk": "⚠️ Additive bradycardia, AV block, ↑ proarrhythmia risk"},


]
# Nettoyage des doublons inversés
seen_pairs = set()
unique_combinations = []

for combo in dangerous_combinations:
    pair = tuple(sorted([combo["Drug A"], combo["Drug B"]]))  # On trie pour normaliser
    if pair not in seen_pairs:
        unique_combinations.append(combo)
        seen_pairs.add(pair)

# Remplace l'ancienne liste par la version nettoyée
dangerous_combinations = unique_combinations

# Symptom Selection
symptom = st.selectbox("🩺 Select a symptom:", ["Select symptom"] + list(symptoms_to_diagnosis.keys()))

# Suggest Diagnosis
if symptom != "Select symptom":
    diagnosis = symptoms_to_diagnosis[symptom]
    st.subheader(f"🔎 Suggested Diagnosis: **{diagnosis}**")
else:
    diagnosis = st.selectbox("Or select a diagnosis:", ["Select diagnosis"] + list(diagnosis_to_treatments.keys()))

# Suggest Treatments
if diagnosis != "Select diagnosis":
    st.subheader("💊 Suggested Treatments")
    treatments = diagnosis_to_treatments[diagnosis]
    selected_treatments = st.multiselect("Select treatments for the patient:", treatments)
else:
    selected_treatments = []

# Display Treatment Details
if selected_treatments:
    st.subheader("⚠️ Drug Interaction Check")

    # Prepare lists
    within_selected = []
    external_interactions = []

    for treatment in selected_treatments:
        for combo in dangerous_combinations:
            if treatment in [combo["Drug A"], combo["Drug B"]]:
                other_drug = combo["Drug B"] if combo["Drug A"] == treatment else combo["Drug A"]

                if other_drug in selected_treatments:
                    # Interaction between the drugs the user selected
                    within_selected.append(combo)
                else:
                    # Interaction with drugs not selected
                    external_interactions.append(combo)

    # Show results
    if within_selected or external_interactions:
        st.error("🚨 Dangerous Drug Interactions Detected!")

        st.markdown("### 🔄 Interactions Between Selected Treatments")
        if within_selected:
            for c in within_selected:
                st.write(f"- **{c['Drug A']}** and **{c['Drug B']}**: {c['Risk']}")
        else:
            st.write("✅ No interactions between selected treatments")

        st.markdown("### ⚠️ Interactions with Other Drugs")
        if external_interactions:
            for c in external_interactions:
                st.write(f"- **{c['Drug A']}** and **{c['Drug B']}**: {c['Risk']}")
        else:
            st.write("✅ No interactions with other drugs")

    else:
        st.success("✅ No dangerous drug interactions detected.")