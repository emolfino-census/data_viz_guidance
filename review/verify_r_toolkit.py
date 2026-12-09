"""Execute nine Python/R counterparts on identical saved inputs and error cases.

Histogram retains its separate 19-group verifier. No generator here uses API mode.
"""
from __future__ import annotations
import argparse
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import platform
import shutil
import subprocess
import sys
import numpy as np
import pandas as pd
from PIL import Image
from verify_histogram_r import Tables

ROOT=Path(__file__).resolve().parents[1]
CONTRACT=ROOT/'review/r_example_contracts.json'
CONTRACTS=json.loads(CONTRACT.read_text())['examples']
RTOL=1e-12
ATOL=1e-8
RUNTIME_KEYS={'python','r','pandas','numpy','matplotlib','requests','timestamp_utc',
              'retrieved_utc','run_utc','output_directory'}
IDS={'state':str,'state_fips':str,'fips':str,'GEOID':str,'county':str}

def frame(path):return pd.read_csv(path,dtype=IDS)
def compare(a,b):pd.testing.assert_frame_equal(a.reset_index(drop=True),b.reset_index(drop=True),check_dtype=False,check_exact=False,rtol=RTOL,atol=ATOL)
def invoke(spec,lang,rscript,out,*,args=None,source_path=None,dataframe=False):
    if dataframe:
        states=spec['states'];years=[2021,2022,2023,2024]
        if lang=='r':
            code=(f'e<-new.env();source({json.dumps(str(ROOT/spec["r"]))},local=e);'
                  f'd<-read.csv({json.dumps(str(source_path or ROOT/spec["input"]))},colClasses="character",check.names=FALSE);'
                  f'e$run(source="dataframe",dataframe=d,states=c({",".join(json.dumps(s) for s in states)}),'
                  f'output_dir={json.dumps(str(out))})')
            command=[rscript,'-e',code]
        else:
            path=ROOT/spec['python'];chart=spec['chart']
            code=(f'import sys,os,json;from pathlib import Path;sys.path.insert(0,{str(path.parent)!r});'
                  f'import pandas as pd;import {path.stem} as m;'
                  f'd=pd.read_csv({str(source_path or ROOT/spec["input"])!r},dtype={{"state":str,"state_fips":str,"GEOID":str,"county":str}});')
            if chart=='area_chart':code+=f'm.main(["--source","dataframe","--states",{",".join(states)!r},"--years","2021,2022,2023,2024","--out",{str(out)!r}],dataframe=d)'
            elif chart=='line_graph':
                code+=f'df,u=m.make_data({years!r},{states!r},source="dataframe",dataframe=d);m.write_outputs(df,u,{years!r},{states!r},Path({str(out)!r}));'
                code+=f'p=Path({str(out)!r})/"linegraph_manifest.json";meta=json.loads(p.read_text());meta.update(m.source_description("dataframe"));p.write_text(json.dumps(meta))'
            elif chart=='stacked_area':
                code+=f'os.environ.update(STACKED_STATES={",".join(states)!r},STACKED_YEARS="2021,2022,2023,2024",STACKED_OUTPUT_DIR={str(out)!r});m.main(source="dataframe",dataframe=d)'
            else:code+=f'm.run(source="dataframe",dataframe=d,states={states!r},output_dir={str(out)!r})'
            command=[sys.executable,'-c',code]
    else:
        flags=list(args if args is not None else spec['args'])
        if source_path:
            key='--input' if '--input' in flags else '--input-file';flags[flags.index(key)+1]=str(source_path)
        command=([sys.executable,str(ROOT/spec['python'])] if lang=='python' else [rscript,str(ROOT/spec['r'])])+flags+[spec['output_flag'],str(out)]
    return subprocess.run(command,cwd=ROOT,capture_output=True,text=True,timeout=150)

def outputs(p,r):
    expected={x.name for x in p.iterdir() if x.is_file()}
    actual={x.name for x in r.iterdir() if x.is_file()}
    assert expected==actual,(expected-actual,actual-expected)
    for name in sorted(expected):
        assert (r/name).stat().st_size>0,name
        if name.endswith('.csv'):compare(frame(p/name),frame(r/name))
        elif name.endswith('.png'):
            with Image.open(r/name) as im:
                im.verify()
            with Image.open(r/name) as im:assert min(im.size)>=400
        elif name.endswith('.svg'):assert '<svg' in (r/name).read_text()
        elif name.endswith('manifest.json'):
            pm=json.loads((p/name).read_text());rm=json.loads((r/name).read_text())
            wanted=set(pm)-RUNTIME_KEYS
            assert wanted<=set(rm),(name,wanted-set(rm))
            for key in wanted:assert pm[key]==rm[key],(name,key,pm[key],rm[key])
            assert 'r' in rm and 'python' not in rm
    return sorted(expected)

def html_values(spec,directory):
    chart=spec['chart']
    csvs={p.name:frame(p) for p in directory.glob('*.csv')}
    if chart=='boxplot':tables=[csvs['boxplot_summary.csv'],csvs['boxplot_county_data.csv'][['NAME','state_name','GEOID','median_income','moe_90','valid_income','valid_moe']]]
    elif chart in ['bubble_chart','scatter_plot']:tables=[csvs[f'{chart}_data.csv'][['state','median_household_income_usd','income_moe_90_usd','poverty_percent','below_poverty_count','below_poverty_count_moe_90','poverty_universe','total_population']]]
    elif chart=='area_chart':tables=[csvs['area_chart_data.csv'][['state','year','persons_below_poverty','moe_90','poverty_status_universe']]]
    elif chart=='stacked_area':
        table=csvs['stacked_area_acs_data.csv'][['state','year','B01001_001E','B01001_002E','B01001_026E','B01001_002M','B01001_026M','male_pct','female_pct']].copy()
        table.columns=['state','year','Total population estimate','Male estimate','Female estimate','Male MOE (90%)','Female MOE (90%)','Male share (%)','Female share (%)'];tables=[table]
    else:tables=[next(iter(csvs.values()))]
    parser=Tables();parser.feed(next(directory.glob('*.html')).read_text())
    assert len(parser.tables)==len(tables)
    assert parser.scoped_headers>=sum(len(t) for t in tables)
    for observed,expected in zip(parser.tables,tables):
        assert observed[0]==list(expected.columns)
        assert len(observed)==len(expected)+1
        for cells,(_,record) in zip(observed[1:],expected.iterrows()):
            assert len(cells)==len(record)
            for text,value in zip(cells,record):
                if pd.isna(value):assert text=='NaN'
                elif isinstance(value,(bool,np.bool_)):assert text.lower()==str(value).lower()
                elif isinstance(value,(int,float,np.number)):np.testing.assert_allclose(float(text),value,rtol=RTOL,atol=ATOL)
                else:assert text==str(value),(text,value)

def invariants(spec,out):
    chart=spec['chart']
    d=frame(next(out.glob('*.csv')))
    if chart in ['bubble_chart','scatter_plot']:
        np.testing.assert_allclose(d.poverty_percent,100*d.below_poverty_count/d.poverty_universe,rtol=RTOL)
    elif chart=='area_chart':
        np.testing.assert_array_equal(d.lower_90_display,np.maximum(0,d.persons_below_poverty-d.moe_90))
        np.testing.assert_array_equal(d.upper_90,d.persons_below_poverty+d.moe_90)
    elif chart=='line_graph':
        for row in d.itertuples():
            factor=1.
            for year in range(row.year,2024):factor*={2021:1.08091182,2022:1.04125145,2023:1.02937903}[year]
            np.testing.assert_allclose([row.to_2024_factor,row.estimate_2024_dollars,row.moe_90_2024_dollars],
                                       [factor,row.estimate_release_dollars*factor,row.moe_90_release_dollars*factor],rtol=RTOL)
    elif chart=='stacked_area':
        np.testing.assert_array_equal(d.B01001_001E,d.B01001_002E+d.B01001_026E)
        np.testing.assert_allclose(d.male_pct+d.female_pct,100,rtol=RTOL)
    elif chart=='population_pyramid':
        assert len(d)==72
        np.testing.assert_allclose(d.groupby('NAME').percent_of_total.sum(),100,rtol=RTOL)
        np.testing.assert_array_equal(d.groupby('NAME')['count'].sum(),d.groupby('NAME').denominator.first())
        old=frame(ROOT/'assets/examples/population_pyramid/population_pyramid_acs.csv')
        compare(d[d.NAME=='Florida'],old)
    elif chart=='nested_categories':
        np.testing.assert_array_equal(d.B03002_002E+d.B03002_012E,d.B03002_001E)
        np.testing.assert_array_equal(d[[f'B03002_{i:03d}E' for i in range(3,10)]].sum(axis=1),d.B03002_002E)
        np.testing.assert_array_equal(d.DP03_0096E+d.DP03_0099E,d.DP03_0095E)
        assert d.set_index('NAME').overlap_count_derived.to_dict()=={'Florida':2792964,'Georgia':1224742}
    elif chart=='uncertainty':
        np.testing.assert_array_equal(d.ci_lower_90,d.B19013_001E-d.B19013_001M)
        np.testing.assert_array_equal(d.ci_upper_90,d.B19013_001E+d.B19013_001M)
    elif chart=='boxplot':
        s=frame(out/'boxplot_summary.csv');county=frame(out/'boxplot_county_data.csv')
        for row in s.itertuples():
            v=county.loc[(county.state_name==row.state)&county.valid_income,'median_income'].to_numpy(float)
            q1,med,q3=np.percentile(v,[25,50,75]);low=q1-1.5*(q3-q1);high=q3+1.5*(q3-q1)
            np.testing.assert_array_equal([row.q1,row.median,row.q3,row.whisker_low,row.whisker_high,row.outlier_count],
                [q1,med,q3,min(v[v>=low]),max(v[v<=high]),sum((v<min(v[v>=low]))|(v>max(v[v<=high])))])

def changed_args(spec,**kwargs):
    flags=list(spec['args'])
    for key,value in kwargs.items():
        flag='--'+key.replace('_','-')
        if flag in flags:
            i=flags.index(flag)+1;j=i
            while j<len(flags) and not flags[j].startswith('--'):j+=1
            flags[i:j]=[str(value)]
        else:flags += [flag,str(value)]
    return flags

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--rscript',default=shutil.which('Rscript'))
    parser.add_argument('--output-root',type=Path,required=True)
    parser.add_argument('--smoke',action='store_true',help='Nine CSV examples only; not the full verification.')
    args=parser.parse_args()
    if not args.rscript:parser.error('An actual Rscript executable is required.')
    out=args.output_root.resolve();out.mkdir(parents=True,exist_ok=True)
    if any(out.iterdir()):parser.error('Use a new or empty output directory.')
    checks={};all_done=False;runtime=None;failure=None
    def success_pair(spec,label,input_path=None,flags=None,dataframe=False):
        folder=out/spec['chart']/label
        for language in ['python','r']:
            proc=invoke(spec,language,args.rscript,folder/language,args=flags,source_path=input_path,dataframe=dataframe)
            assert proc.returncode==0,f'{spec["chart"]}/{label}/{language}: {proc.stderr}'
        files=outputs(folder/'python',folder/'r');html_values(spec,folder/'r')
        checks[f'{spec["chart"]}/{label}']={'passed':True,'files':files}
        print('PASS',spec['chart'],label,flush=True)
        return folder
    def reject_pair(spec,label,data=None,flags=None):
        path=None
        if data is not None:
            path=out/'fixtures'/f'{spec["chart"]}_{label}.csv';path.parent.mkdir(exist_ok=True);data.to_csv(path,index=False)
        for language in ['python','r']:
            proc=invoke(spec,language,args.rscript,out/spec['chart']/label/language,args=flags,source_path=path)
            assert proc.returncode!=0,f'{language} unexpectedly accepted {spec["chart"]}/{label}'
        checks[f'{spec["chart"]}/reject_{label}']={'passed':True}
    try:
        for spec in CONTRACTS:
            folder=success_pair(spec,'saved_csv')
            invariants(spec,folder/'r')
            if runtime is None:runtime=json.loads(next((folder/'r').glob('*manifest.json')).read_text())['r']
        if not args.smoke:
            for spec in CONTRACTS:
                success_pair(spec,'dataframe',dataframe=True)
                data=frame(ROOT/spec['input'])
                first='state' if spec['chart'] in ['bubble_chart','scatter_plot'] else 'NAME'
                reject_pair(spec,'missing_geography_column',data.drop(columns=first))
                reject_pair(spec,'duplicate_observation',pd.concat([data,data.iloc[[0]]],ignore_index=True))

            by={s['chart']:s for s in CONTRACTS}
            for chart in ['bubble_chart','scatter_plot']:
                s=by[chart];d=frame(ROOT/s['input'])
                for label,key,value in [('zero_denominator','poverty_universe',0),('negative_estimate','median_household_income_usd',-666666666),('numerator_above_universe','below_poverty_count',1e12),('wrong_release','year',2023)]:
                    bad=d.copy();bad.loc[0,key]=value;reject_pair(s,label,bad)
                mapping={'state':'NAME','median_household_income_usd':'B19013_001E','income_moe_90_usd':'B19013_001M','poverty_universe':'B17001_001E','below_poverty_count':'B17001_002E','below_poverty_count_moe_90':'B17001_002M','total_population':'B01003_001E'}
                p=out/'fixtures'/f'{chart}_raw.csv';d.rename(columns=mapping).to_csv(p,index=False);success_pair(s,'raw_census_schema',input_path=p)

            s=by['boxplot'];d=frame(ROOT/s['input'])
            reject_pair(s,'insufficient_counties',d.groupby('state_name',sort=False).head(3))
            bad=d.copy();bad.loc[0,'GEOID']='bad';bad=bad.drop(columns=['state','county','B19013_001E','B19013_001M']);reject_pair(s,'malformed_identifier',bad)
            # Small n where R's default boxplot hinges differ from NumPy type-7 percentiles.
            fixture=pd.DataFrame({'NAME':['A','B','C','D','E','F','G'],'state_name':['Florida']*7,
                'GEOID':[f'12{i:03d}' for i in range(1,8)],'median_income':[1,2,3,4,100,0,-666666666],
                'moe_90':[1,1,1,1,-1,1,np.nan],'year':[2024]*7})
            p=out/'fixtures/box_hinges.csv';fixture.to_csv(p,index=False)
            success_pair(s,'type7_quantiles_exclusions_moe',input_path=p,flags=changed_args(s,states='Florida'))

            s=by['uncertainty'];d=frame(ROOT/s['input'])
            for label,key,value in [('negative_moe','B19013_001M',-1),('zero_estimate','B19013_001E',0)]:
                bad=d.copy();bad.loc[0,key]=value;reject_pair(s,label,bad)
            bad=d.copy();bad.loc[0,'B19013_001M']=2*bad.loc[0,'B19013_001E'];p=out/'fixtures/uncertainty_negative_endpoint.csv';bad.to_csv(p,index=False);success_pair(s,'unclipped_negative_endpoint',input_path=p)

            s=by['population_pyramid'];d=frame(ROOT/s['input'])
            for label,key in [('nonadditive_total','B01001_001E'),('unreconciled_age_bin','B01001_003E')]:
                bad=d.copy();bad.loc[0,key]+=1;reject_pair(s,label,bad)
            success_pair(s,'count_mode',flags=changed_args(s,mode='count'))

            s=by['nested_categories'];d=frame(ROOT/s['input'])
            for label,key in [('origin_partition','B03002_012E'),('nested_race_partition','B03002_003E'),('insured_partition','DP03_0099E')]:
                bad=d.copy();bad.loc[0,key]+=1;reject_pair(s,label,bad)
            bad=d.copy();bad.loc[0,'DP03_0097E']=bad.loc[0,'DP03_0096E']+1;reject_pair(s,'coverage_containment',bad)
            bad=d.copy();bad.loc[0,['DP03_0097E','DP03_0098E']]=0;reject_pair(s,'negative_overlap',bad)

            for chart in ['area_chart','stacked_area']:
                s=by[chart];reject_pair(s,'nonconsecutive_years',flags=changed_args(s,years='2021,2022,2024'))
                reject_pair(s,'unsupported_2020',flags=changed_args(s,years='2020,2021'))
            s=by['area_chart'];d=frame(ROOT/s['input']);bad=d.copy();bad.loc[0,'B17001_002E']=bad.loc[0,'B17001_001E']+1;reject_pair(s,'poverty_numerator',bad)
            bad=d.copy();bad.loc[0,'B17001_002M']=bad.loc[0,'B17001_002E']+1;p=out/'fixtures/area_floor.csv';bad.to_csv(p,index=False);success_pair(s,'display_lower_bound_zero',input_path=p)
            s=by['line_graph'];reject_pair(s,'unsupported_2020',flags=changed_args(s,years='2020,2021'))
            d=frame(ROOT/s['input']);bad=d.copy();bad.loc[0,'B19013_001E']=-666666666;p=out/'fixtures/line_missing.csv';bad.to_csv(p,index=False);success_pair(s,'sentinel_and_gap',input_path=p,flags=changed_args(s,years='2021,2022,2024'))
            s=by['stacked_area'];d=frame(ROOT/s['input']);bad=d.copy();bad.loc[0,'B01001_001E']+=1;reject_pair(s,'nonadditive_partition',bad)
            bad=d.copy();bad.loc[0,'B01001_002M']=-1;reject_pair(s,'negative_moe',bad)

            # Test the actual graphical mapping/calendar helpers, not just the manifest claims.
            common=ROOT/'ACS_Examples_Builder/examples/r/common/toolkit.R'
            code=f'toolkit_r_root<-{json.dumps(str(common.parents[1]))};source({json.dumps(str(common))});stopifnot(all.equal(bubble_marker_areas(c(5,15,30)),c(5,15,30)/30*1700));g<-line_calendar_grid(data.frame(year=c(2021,2022,2024),estimate_2024_dollars=c(1,2,4)),c(2021,2022,2024));stopifnot(is.na(g$estimate_2024_dollars[g$year==2023]))'
            proc=subprocess.run([args.rscript,'-e',code],capture_output=True,text=True,timeout=30)
            assert proc.returncode==0,proc.stderr
            checks['graphical_helpers/area_proportionality_and_missing_year_break']={'passed':True}
        all_done=True
    except Exception as exc:
        failure=f'{type(exc).__name__}: {exc}'
        raise
    finally:
        def git(*a):return subprocess.run(['git',*a],cwd=ROOT,capture_output=True,text=True).stdout.strip()
        sources=[CONTRACT,Path(__file__),ROOT/'review/verify_histogram_r.py']
        sources+=list((ROOT/'ACS_Examples_Builder/examples/r').rglob('*.R'))
        sources+=list((ROOT/'ACS_Examples_Builder/examples/r/data').glob('*'))
        sources+=[ROOT/s['python'] for s in CONTRACTS]+[ROOT/s['input'] for s in CONTRACTS]
        sources+=list((ROOT/'ACS_Examples_Builder/examples/python').glob('*/common/*.py'))
        report={'passed':all_done and not args.smoke,'scope':'nine additional examples; Histogram is verified separately',
            'smoke_only':args.smoke,'check_groups_passed':len(checks),'checks':checks,'error':failure,
            'timestamp_utc':datetime.now(timezone.utc).isoformat(),'git_head':git('rev-parse','HEAD'),
            'git_worktree_dirty':bool(git('status','--porcelain')),
            'environment':{'r':runtime,'python':platform.python_version(),'pandas':pd.__version__,'numpy':np.__version__},
            'tolerance':{'rtol':RTOL,'atol':ATOL},
            'source_sha256':{str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(set(sources))},
            'limits':['Executed CSV and data.frame routes; no R API/Excel implementation or fresh authenticated Census API run.',
                      'Inputs include the official B01001 bulk extract and supplied saved exports; see data/provenance.json.',
                      'Computational and file checks do not establish independent participant success, full Section 508 conformance, deployment, or sponsor acceptance.']}
        (out/'verification.json').write_text(json.dumps(report,indent=2)+'\n')
        print(json.dumps({k:v for k,v in report.items() if k not in ['source_sha256','checks']},indent=2))
    if not args.smoke:assert report['passed']

if __name__=='__main__':main()
