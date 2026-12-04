"""Run notebook preflights without Google Drive or historical raw files."""
import ast,copy,json,pathlib,sys,tempfile,time
import nbformat
import numpy as np

ROOT=pathlib.Path(__file__).resolve().parents[1]
notebook_path=ROOT/'willow/exact-and-frontier/willow_v31_exact_decoder_dem_augmentation.ipynb'
nb=nbformat.read(notebook_path,as_version=4);nbformat.validate(nb)
ns={}
cell=next(c for c in nb.cells if c.cell_type=='code' and 'V1_AUGMENTATION_SOURCE=' in c.source)
exec(compile(cell.source,'v31_embedded.py','exec'),ns)
Z,E,V=(ns[k] for k in ('Z','E','V'))
exec(compile(ns['V31_TEST_SOURCE'],'v31_tests.py','exec'),V.__dict__)

def candidate_equivalence():
    original_enumerate_source="def enumerate_candidates(cases,q,config,groupdir):\n    registry={};audit=[];seen_cliques=0;new_family_total=0\n    for c in cases:\n        for S in c['native']:\n            if len(S)>config['max_native_order']:raise ValueError('Native support exceeds MAX_NATIVE_ORDER; increase the declared exact moment budget')\n            register_family(registry,c,S,'O')\n    for c in tqdm(cases,desc='All-pair mechanism candidates after the pair screen'):\n        adjacency,edges=build_strong_graph(c,q,min(config['cutoffs'].values()),config)\n        reasons=collections.Counter();local=0\n        def consider(S):\n            nonlocal seen_cliques,local,new_family_total\n            seen_cliques+=1;local+=1\n            if seen_cliques>config['max_screened_cliques']:raise MemoryError('Screened-clique budget exceeded; raise budget explicitly, never silently truncate')\n            S=tuple(sorted(S));order=len(S)\n            if S in c['native']:\n                reasons['already_present_support']+=1;return\n            if not all(pair_value(c,q,a,b)>=config['cutoffs'][order] for a,b in itertools.combinations(S,2)):\n                reasons['pair_cutoff']+=1;return\n            decomps,logical=decompose(c,S,config['max_decompositions'])\n            if not decomps:\n                reasons[str(logical)]+=1;return\n            before=len(registry);key=register_family(registry,c,S,'N')\n            if len(registry)>before:new_family_total+=1\n            c['new'][S]={'key':key,'decompositions':decomps,'logical':int(logical)}\n            reasons['screened_new_instance']+=1\n            if new_family_total>config['max_candidate_families']:\n                raise MemoryError('Candidate-family budget exceeded; no family was silently dropped')\n        # Enumerating screened cliques followed by the exact two-component check is\n        # an algebraically equivalent pruning order, not unconstrained clique augmentation.\n        for a in range(c['D']):\n            for b in sorted(v for v in adjacency[a] if v>a):\n                consider((a,b))\n                shared=adjacency[a]&adjacency[b]\n                for d in sorted(v for v in shared if v>b):\n                    consider((a,b,d))\n                    for e in sorted(v for v in shared&adjacency[d] if v>d):consider((a,b,d,e))\n        audit.append({'case':c['id'],'pair_edges':edges,'screened_cliques':local,**dict(reasons)})\n        write_json(Path(groupdir)/'candidate_generation_audit.json',audit)\n    return registry\n"
    old_ns=dict(Z.__dict__)
    exec(compile(original_enumerate_source,'old_candidates.py','exec'),old_ns)
    cfg=V.default_config();cfg.update(max_screened_cliques=20000,max_candidate_families=100000,cutoffs={2:.015,3:.011,4:.007})
    rng=np.random.default_rng(314)
    def case(D,random=False):
        text='\n'.join(f'error(.01) D{i}'+(' L0' if i==D-1 else '') for i in range(D))
        edges=[(i,j) for i in range(D) for j in range(i+1,D) if (rng.random()<.45 if random else j==i+1)]
        text+='\n'+'\n'.join(f'error(.01) D{i} D{j}'+(' L0' if random and rng.random()<.2 else '') for i,j in edges)
        text+='\n'+'\n'.join(f'detector({i},0,0) D{i}' for i in range(D))
        c=Z.parse_case({'id':'equivalence'},Z.stim.DetectorErrorModel(text),np.array([[i,0,0] for i in range(D)],float))
        c['site']=np.arange(D,dtype=np.int64)
        return c
    with tempfile.TemporaryDirectory() as temp:
        for i in range(12):
            c=case(8,True);q=rng.uniform(0,.025,(4,8,8,1))
            if i%3==0:q.fill(.02)
            if i%3==1:q[3,1,4,0]=np.nan
            a,b=({**c,'new':{},'families':{}} for _ in range(2))
            x=old_ns['enumerate_candidates']([a],q,cfg,pathlib.Path(temp)/'old')
            y=Z.enumerate_candidates([b],q,cfg,pathlib.Path(temp)/'new')
            assert set(x)==set(y),(i,set(x)^set(y))
            assert a['new']==b['new']
            for key in x:
                assert {k:sorted(v) for k,v in x[key]['occurrences'].items()}=={k:sorted(v) for k,v in y[key]['occurrences'].items()}
        c=case(80);q=np.full((4,80,80,1),.02)
        try:old_ns['enumerate_candidates']([{**c,'new':{},'families':{}}],q,cfg,pathlib.Path(temp)/'old_dense')
        except MemoryError:pass
        else:raise AssertionError('Dense fixture did not exercise old search budget')
        start=time.perf_counter();Z.enumerate_candidates([c],q,cfg,pathlib.Path(temp)/'new_dense')
        print('PASS constructible-first search: 12 exact old/new candidate-set comparisons; dense case passes same budget that rejects old search; seconds',time.perf_counter()-start)

candidate_equivalence()
exec(compile(next(c.source for c in nb.cells if c.cell_type=='code' and c.source.startswith('V1_SELF_TEST_SOURCE=')),'v1_self_tests.py','exec'),ns)
results={'numerics':V.v31_numerical_tests(),'bootstrap':V.v31_bootstrap_tests(),'integration':V.v31_integration_tests()}
print(json.dumps(results,indent=2))
