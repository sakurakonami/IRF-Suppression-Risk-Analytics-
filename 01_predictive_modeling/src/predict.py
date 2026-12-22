import sys, os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

import pandas as pd
import joblib
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
PROCESSED_DIR = PROJECT_ROOT / 'processed'
OUTPUTS_DIR = PROJECT_ROOT / 'outputs'

SAFE_FEATURES = [
    'pressure_ulcer_sir',
    'falls_major_injury_sir',
    'dtc_rs_rate_pct',
    'ppr_obs_rate_pct',
]

df = pd.read_csv(PROCESSED_DIR / 'model_input.csv')
model = joblib.load(OUTPUTS_DIR / 'model.pkl')

X = df[SAFE_FEATURES].fillna(0)
df['risk_probability'] = model.predict_proba(X)[:, 1]

df['risk_tier'] = pd.cut(
    df['risk_probability'],
    bins=[-0.01, 0.33, 0.66, 1.01],
    labels=['Low', 'Medium', 'High']
)

def top_driver(row):
    drivers = []
    if row['has_pu_issue']:    drivers.append('Pressure Ulcer')
    if row['has_falls_issue']: drivers.append('Falls')
    if row['has_dtc_issue']:   drivers.append('DTC')
    if row['has_ppr_issue']:   drivers.append('PPR')
    return ', '.join(drivers) if drivers else 'None'

df['top_risk_driver'] = df.apply(top_driver, axis=1)

def recommend(row):
    if row['risk_tier'] != 'High':
        return 'Routine monitoring'
    d = row['top_risk_driver']
    if 'DTC' in d or 'PPR' in d:
        return 'Clinical workflow review'
    if 'Pressure Ulcer' in d or 'Falls' in d:
        return 'Quality measure review'
    return 'IT/reporting support check'

df['recommended_outreach'] = df.apply(recommend, axis=1)

out = df[[
    'ccn', 'provider_name', 'city', 'state', 'cms_region',
    'risk_probability', 'risk_tier', 'top_risk_driver',
    'recommended_outreach', 'Negative Score Count', 'composite_score'
]]
out.to_csv(OUTPUTS_DIR / 'facility_risk_scores.csv', index=False)
print(out['risk_tier'].value_counts())
print("Saved to", OUTPUTS_DIR / 'facility_risk_scores.csv')