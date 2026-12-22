import pandas as pd
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
RAW_DIR = PROJECT_ROOT / 'raw'
PROCESSED_DIR = PROJECT_ROOT / 'processed'

def load_and_merge(raw_dir=None):
    if raw_dir is None:
        raw_dir = RAW_DIR
    else:
        raw_dir = Path(raw_dir)

    composite = pd.read_csv(raw_dir / 'irf_composite_index.csv')
    scorecard = pd.read_csv(raw_dir / 'irf_facility_scorecard.csv')
    df = composite.merge(scorecard, on='ccn', how='inner', suffixes=('', '_sc'))
    return df

def engineer_features(df):
    df['has_pu_issue']    = (df['pu_score']    < 0).astype(int)
    df['has_falls_issue'] = (df['falls_score'] < 0).astype(int)
    df['has_dtc_issue']   = (df['dtc_score']   < 0).astype(int)
    df['has_ppr_issue']   = (df['ppr_score']   < 0).astype(int)

    df['num_negative_measures'] = (
        df[['has_pu_issue','has_falls_issue','has_dtc_issue','has_ppr_issue']].sum(axis=1)
    )

    df['pressure_ulcer_sir']     = pd.to_numeric(df['pressure_ulcer_sir'], errors='coerce')
    df['falls_major_injury_sir'] = pd.to_numeric(df['falls_major_injury_sir'], errors='coerce')
    df['dtc_rs_rate_pct']        = pd.to_numeric(df['dtc_rs_rate_pct'], errors='coerce')
    df['ppr_obs_rate_pct']       = pd.to_numeric(df['ppr_obs_rate_pct'], errors='coerce')

    def bench_flag(series):
        return series.map({
            'Better than the National Benchmark': 1,
            'No Different than the National Benchmark': 0,
            'Worse than the National Benchmark': -1,
        })
    def rate_flag(series):
        return series.map({
            'Better than the National Rate': 1,
            'No Different than the National Rate': 0,
            'Worse than the National Rate': -1,
        })

    df['pu_bench_enc']    = bench_flag(df['pressure_ulcer_vs_benchmark'])
    df['falls_bench_enc'] = bench_flag(df['falls_vs_benchmark'])
    df['dtc_bench_enc']   = rate_flag(df['dtc_vs_benchmark'])
    df['ppr_bench_enc']   = rate_flag(df['ppr_vs_benchmark'])

    df['high_risk'] = (df['Negative Score Count'] >= 2).astype(int)

    return df

FEATURE_COLUMNS = [
    'has_pu_issue', 'has_falls_issue', 'has_dtc_issue', 'has_ppr_issue',
    'num_negative_measures',
    'pressure_ulcer_sir', 'falls_major_injury_sir',
    'dtc_rs_rate_pct', 'ppr_obs_rate_pct',
    'pu_bench_enc', 'falls_bench_enc', 'dtc_bench_enc', 'ppr_bench_enc',
    'composite_score',
]