"""Build explicit saved-data inputs; never reconstruct unknown raw Census cells.

The two external inputs are the supplied executed Nested Categories export and
the official 2024 ACS 1-year B01001 table-based summary file. No API key is used.
"""
from __future__ import annotations
import argparse
import ast
import hashlib
import json
from pathlib import Path
from datetime import datetime, timezone
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DEST = ROOT / 'ACS_Examples_Builder/examples/r/data'
SUMMARY_URL = 'https://www2.census.gov/programs-surveys/acs/summary_file/2024/table-based-SF/data/1YRData/acsdt1y2024-b01001.dat'

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--pyramid-summary-file', type=Path, required=True)
    parser.add_argument('--nested-export', type=Path, required=True)
    args = parser.parse_args()
    DEST.mkdir(parents=True, exist_ok=True)
    tree = ast.parse((ROOT/'ACS_Examples_Builder/examples/python/04_distributions/common/county_income.py').read_text())
    state_fips = next(ast.literal_eval(n.value) for n in tree.body if isinstance(n, ast.Assign)
                      and any(isinstance(t,ast.Name) and t.id=='STATE_FIPS' for t in n.targets))
    records = []
    def save(name, df, source, transform, source_url=None):
        path = DEST / f'{name}.csv'
        df.to_csv(path, index=False)
        records.append({'input':str(path.relative_to(ROOT)), 'sha256':sha(path),
                        'source':str(source.relative_to(ROOT)) if source.is_relative_to(ROOT) else source.name,
                        'source_sha256':sha(source), 'source_url':source_url,
                        'transformation':transform,'rows':len(df),'columns':list(df.columns)})

    p=ROOT/'assets/examples/bubble_chart/bubble_chart_data.csv'
    save('relationships',pd.read_csv(p),p,'Preserve the normalized Python input schema and its source counts; no estimate changes.')
    p=ROOT/'assets/examples/area_chart/area_chart_data.csv';d=pd.read_csv(p)
    a=d.rename(columns={'state':'NAME','persons_below_poverty':'B17001_002E',
                        'poverty_status_universe':'B17001_001E','moe_90':'B17001_002M'})
    a['state']=a.NAME.map(state_fips)
    save('area_chart',a[['NAME','state','year','B17001_001E','B17001_002E','B17001_002M']],p,
         'Rename retained published counts/MOE to Census variable IDs; join full state name to the existing FIPS mapping.')
    p=ROOT/'assets/examples/line_graph/linegraph_acs_income_2024_dollars.csv';d=pd.read_csv(p,dtype={'fips':str})
    a=d.rename(columns={'state':'NAME','fips':'state','estimate_release_dollars':'B19013_001E','moe_90_release_dollars':'B19013_001M'})
    save('line_graph',a[['NAME','state','year','B19013_001E','B19013_001M']],p,
         'Reuse original release-dollar estimates and MOEs; recalculate conversion factors independently in each language.')
    p=ROOT/'assets/examples/stacked_area/stacked_area_acs_data.csv';d=pd.read_csv(p,dtype={'state_fips':str})
    a=d.rename(columns={'state':'NAME','state_fips':'state'})
    cols=['B01001_001E','B01001_002E','B01001_026E','B01001_002M','B01001_026M']
    save('stacked_area',a[['NAME','state','year',*cols]],p,'Reuse retained population estimates and sex MOEs; recompute shares.')
    p=ROOT/'assets/examples/uncertainty/uncertainty_acs.csv';d=pd.read_csv(p)
    save('uncertainty',d[['NAME','B19013_001E','B19013_001M']].assign(year=2024),p,
         'Reuse retained estimate/MOE; document the 2024 release; recalculate interval endpoints.')
    p=args.nested_export.resolve();d=pd.read_csv(p,dtype={'state':str})
    needed=['B03002_'+f'{i:03d}E' for i in [*range(1,10),12]]+[f'DP03_{i:04d}E' for i in range(95,100)]
    if not set(needed).issubset(d):raise ValueError('Nested input must retain every original source count.')
    save('nested_categories',d,p,'Preserve the complete 24-column export from the supplied Unit 7 execution, including original counts.')
    p=args.pyramid_summary_file.resolve();d=pd.read_csv(p,sep='|',dtype=str)
    rows=[]
    for name in ['Florida','Georgia']:
        geo='0400000US'+state_fips[name];match=d[d.GEO_ID==geo]
        if len(match)!=1:raise ValueError('Expected one summary-file state record: '+geo)
        row=match.iloc[0]
        rows.append({'NAME':name,'state':state_fips[name],'year':2024,
                     **{f'B01001_{i:03d}E':int(row[f'B01001_E{i:03d}']) for i in range(1,50)}})
    save('population_pyramid',pd.DataFrame(rows),p,
         'Select state GEO_IDs 0400000US12 and 0400000US13; rename E001..E049 to API-style IDs; retain actual age cells, not inferred allocations.',SUMMARY_URL)
    (DEST/'provenance.json').write_text(json.dumps({'prepared_utc':datetime.now(timezone.utc).isoformat(),
        'limits':['Saved-input preparation is distinct from a new authenticated API run.',
                  'The pyramid was obtained from the official bulk table; other sources are existing supplied exports.',
                  'These inputs do not replace the original published Python outputs.'], 'inputs':records},indent=2)+'\n')
    print('Prepared',len(records),'documented saved-input files.')

if __name__=='__main__':main()
