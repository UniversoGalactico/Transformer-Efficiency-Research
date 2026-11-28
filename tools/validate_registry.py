"""Validate internal archive consistency, never certify science or publication rights."""
from pathlib import Path, PurePosixPath
import json, re, sys, math, statistics, hashlib
ROOT = Path(__file__).resolve().parents[1]
STATUSES = {'VERIFIED_THEORETICAL','INDEPENDENTLY_REPRODUCED','ORIGINAL_EXPERIMENT_ONLY','PRELIMINARY','HYPOTHESIS','REFUTED','INCONCLUSIVE'}
AGENTS={f'AG{i:02d}' for i in range(1,11)}|{'INTEGRATION'}
def require(ok,msg):
    if not ok: raise ValueError(msg)
def strict_json(path):
    def unique(pairs):
        out={}
        for k,v in pairs:
            require(k not in out,'Duplicate JSON key: '+k);out[k]=v
        return out
    def reject(x):raise ValueError('Nonfinite JSON constant: '+x)
    return json.loads(path.read_text(encoding='utf-8'),object_pairs_hook=unique,parse_constant=reject)
def number(x):return type(x) in (int,float) and math.isfinite(x)
def digest(x):return isinstance(x,str) and re.fullmatch('[0-9a-f]{64}',x) is not None
def validate(root=ROOT):
    root=Path(root).resolve()
    def existing(relative):
        require(isinstance(relative,str) and relative and '\\' not in relative and ':' not in relative,'Invalid path')
        pp=PurePosixPath(relative);require(not pp.is_absolute() and all(x not in ('..','.') for x in relative.split('/')) and pp.as_posix()==relative,'Unsafe relative path: '+relative)
        path=root/relative;require(not any(x.is_symlink() for x in [path,*path.parents] if x!=root and x.is_relative_to(root)) and path.resolve().is_relative_to(root) and path.is_file(),'Missing or unsafe relative file: '+relative)
        return path
    def load(name,version=True):
        obj=strict_json(existing(name));require(isinstance(obj,dict),'Expected JSON object: '+name)
        if version:require(type(obj.get('schema_version')) is int and obj['schema_version']==1,'Unsupported schema: '+name)
        return obj
    def index(records,typ):
        require(isinstance(records,list),'Expected array');out={}
        for row in records:
            require(isinstance(row,dict),'Expected object');key=row['id'];require(isinstance(key,str) and re.fullmatch(r'TER-(?:AG(?:0[1-9]|10)|INT)-'+typ+r'\d{3}',key) and key not in out,'Duplicate or invalid ID: '+str(key));out[key]=row
        return out
    c=index(load('CLAIMS_REGISTRY.json')['claims'],'C');e=index(load('EXPERIMENT_REGISTRY.json')['experiments'],'E');n=index(load('NEGATIVE_RESULTS.json')['negative_results'],'N');k=load('KNOWLEDGE_INDEX.json')
    require(len(k['claim_ids'])==len(c) and set(k['claim_ids'])==set(c),'Index differs from claims');require({r['agent'] for r in c.values()}==AGENTS,'Missing workstream')
    for name in k['registries']+k['documents']:existing(name)
    require(set(k['registries'])=={'CLAIMS_REGISTRY.json','EXPERIMENT_REGISTRY.json','NEGATIVE_RESULTS.json'},'Missing required registry')
    for cid,row in c.items():
        prefix=cid.rsplit('-',1)[0];require(row['agent']==('INTEGRATION' if prefix=='TER-INT' else prefix[4:]),'Agent/ID mismatch');require(row['status'] in STATUSES and row['experiment_id'] in e,'Invalid evidence or experiment link: '+cid)
        exp=e[row['experiment_id']];require(exp['claim_id']==cid and exp['id'].rsplit('-',1)[0]==prefix,'Broken reciprocal experiment link: '+cid)
        if row['negative_id'] is not None:
            neg=n[row['negative_id']];require(neg['claim_id']==cid and neg['id'].rsplit('-',1)[0]==prefix and neg['status'] in STATUSES,'Broken negative link: '+cid)
            require(neg['status']==row['status'],'Inconsistent negative evidence status: '+neg['id'])
        require(type(exp['independent_reproduction']) is bool and exp['independent_reproduction']==(row['status']=='INDEPENDENTLY_REPRODUCED'),'Inconsistent reproduction status: '+cid)
        require(exp.get('external_independent_replication',False) is False and row['status'] != 'INDEPENDENTLY_REPRODUCED','External replication is not evidenced in this candidate')
        require(type(exp.get('same_auditor_reproduction',False)) is bool,'Invalid same-auditor reproduction flag')
        existing(row['document']);ev=row['evidence'];require(isinstance(ev,dict) and exp['source_evidence']==ev,'Inconsistent evidence objects: '+cid)
        if ev.get('public_locator'):existing(ev['public_locator'])
        if ev.get('sha256') is not None:require(digest(ev['sha256']),'Invalid digest: '+cid)
        if exp.get('historical_record_crosscheck'):
            existing(exp['historical_record_crosscheck']);require(all(digest(x) for x in exp['historical_source_sha256']),'Invalid raw source digest')
    require({r['experiment_id'] for r in c.values()}==set(e),'Orphaned experiments');require({r['negative_id'] for r in c.values() if r['negative_id']}==set(n),'Orphaned negatives')
    r=load('results/compatibility_audit.json',False);require(r['status']=='PASS' and len(r['variants'])==4,'Unexpected smoke summary')
    expected={('sdpa','swiglu','full'),('sdpa','localgate','full'),('shell_stable','localgate','full'),('sdpa','localgate','adaptive')};require({(x['attention'],x['ffn'],x['head']) for x in r['variants']}==expected,'Wrong variants')
    for x in r['variants']:
        for key in ('causality_max_abs','dedup_gradient_max_abs'):require(number(x[key]) and 0<=x[key]<2e-5,'Invalid compatibility tolerance')
        require(type(x['parameters']) is int and x['parameters']>0 and number(x['loss']),'Invalid compatibility measurement')
    require(number(r['shared_prefix_max_abs']) and 0<=r['shared_prefix_max_abs']<2e-5,'Shared-prefix tolerance')
    r2=load('results/round2_audit.json');groups={'attention_stress':945,'cache_boundary':3,'cache_equivalence':320,'head_boundary':1,'head_consistency':96,'integrated_model':540}
    for key in ('original_code','proposed_private_patch'):
        require(set(r2[key])==set(groups),'Unexpected test group')
        for g,total in groups.items():
            a=r2[key][g];require(set(a)=={'PASS','FAIL'} and all(type(x) is int and x>=0 for x in a.values()) and sum(a.values())==total,'Invalid audit count')
    require(sum(x['FAIL'] for x in r2['original_code'].values())==3 and sum(x['FAIL'] for x in r2['proposed_private_patch'].values())==0,'Unexpected recorded failures')
    mg=r2['mathematical_reference']['groups']; expected_math={'dense_hybrid_reference':336,'extreme_negative_logits':5,'ffn_projection_equivalence':216,'ffn_shapes':624}
    require(set(mg)==set(expected_math),'Unexpected mathematical reference group')
    for g,total in expected_math.items():
        a=mg[g];require(set(a)=={'PASS','FAIL'} and all(type(x) is int and x>=0 for x in a.values()) and sum(a.values())==total,'Invalid mathematical audit count')
    require(mg['extreme_negative_logits']['FAIL']==1 and sum(x['FAIL'] for x in mg.values())==1,'Known counterexample missing')
    more=r2['additional_workstreams'];require(set(more)=={'AG02','AG06','AG07','AG08'},'Additional workstream summary incomplete')
    require(more['AG02']['historical_suite_exit_code']==0 and more['AG02']['output_records']==108 and more['AG07']['historical_suite_exit_code']==0 and more['AG07']['unit_tests_passed']==8 and more['AG08']['historical_suite_exit_code']==0,'Wrong historical suite summary')
    require(more['AG06']['new_synthetic_groups']=={'arithmetic_roundtrip':{'PASS':120},'framed_codec':{'PASS':24},'hybrid_roundtrip':{'PASS':576},'lz_roundtrip':{'PASS':96}},'Wrong codec summary')
    require(len(more['AG08']['configurations'])==4 and all(number(x['max_output_error']) and x['max_output_error']==0 and number(x['gradient_relative_error']) and 0<=x['gradient_relative_error']<4e-8 for x in more['AG08']['configurations']),'Wrong deduplication summary')
    rows=r2['isolated_attention_benchmark'];require(len(rows)==6 and {(x['method'],x['length']) for x in rows}=={(m,t) for m in ('sdpa','shell_stable') for t in (512,2048,8192)},'Invalid benchmark grid')
    for x in rows:
        require(len(x['times_ms'])==5 and all(number(v) and v>0 for v in x['times_ms']) and number(x['median_ms']) and abs(statistics.median(x['times_ms'])-x['median_ms'])<1e-8,'Benchmark arithmetic mismatch')
    cross=load('results/historical_crosscheck.json')['workstreams'];require(len(cross)==10 and {r['agent'] for r in cross}==AGENTS-{'INTEGRATION'},'Historical workstreams missing')
    for x in cross:require(all(digest(y) for y in x['source_sha256']),'Invalid crosscheck digest')
    for er in e.values():
        if er.get('historical_record_crosscheck'):
            agent=c[er['claim_id']]['agent'];xr=next(x for x in cross if x['agent']==agent);require(er['historical_source_sha256']==xr['source_sha256'],'Historical crosscheck differs from registry')
    legal=load('legal/PUBLICATION_CLEARANCE.json');require(legal['status']=='OWNER_AUTHORIZED' and legal['publication_verdict']=='AUTHORIZED_FOR_PUBLICATION' and legal['owner_approval'] is True and legal['owner_rights_attested'] is True and legal['attribution']=='UniversoGalactico' and legal['authorization_date']=='2026-11-28' and legal['license_granted'] is True and legal['license_approved'] is True and legal['technical_status']=='READY_FOR_PUBLICATION' and legal['proposed_license']=='Apache-2.0' and all(legal[x] is False for x in ('original_source_included','historical_data_included','weights_included')),'Unexpected release status; do not bypass review')
    require(legal['license_text_sha256']==hashlib.sha256(existing('LICENSE').read_bytes()).hexdigest()== 'cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30','Unexpected license text')
    return {'claims':len(c),'experiments':len(e),'negative_observations':len(n),'status':'PASS','scope':'registry consistency only; not scientific verification or release authorization'}
if __name__=='__main__':
    try:print(json.dumps(validate(),indent=2))
    except (ValueError,KeyError,OSError,TypeError,AttributeError,StopIteration) as exc:print(f'Validation failed: {exc}',file=sys.stderr);sys.exit(1)
