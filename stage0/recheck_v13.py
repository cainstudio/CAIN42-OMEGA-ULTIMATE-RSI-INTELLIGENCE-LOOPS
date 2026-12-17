"""Recompute the V13 figures from its published per-task rows. Standard library only.
usage: recheck_v13.py FOLDER   (FOLDER = cain42-superorganism-v13-meta-eval-transfer)"""
import json,sys,collections,statistics as st
F=sys.argv[1]; ok=collections.defaultdict(list); n=0; fam=collections.defaultdict(list)
for l in open(F+'/raw/v13_raw_evaluations.jsonl'):
    r=json.loads(l); n+=1; s=r['status']==1; ok[r['domain'],r['arm'],r['seed']].append(s); fam[r['domain'],r['arm'],r['family']].append(s)
S={(r['domain'],r['arm'],r['seed']):r for r in map(json.loads,open(F+'/raw/v13_seed_summaries.jsonl'))}
assert set(S)==set(ok) and all(sum(v)==S[k]['solved'] and len(v)==S[k]['n_tasks'] for k,v in ok.items())
seeds=sorted({k[2] for k in ok}); print(f'{n} evaluations, {len(seeds)} seeds, {len({k[0] for k in ok})} domains; per-task rows agree with every seed summary')
def cmp(d,a,b,note=''):
    x=[100*(st.mean(ok[d,a,s])-st.mean(ok[d,b,s])) for s in seeds]; m=st.mean(x); h=2.0930*st.stdev(x)/len(x)**.5
    ops=sum(S[d,a,s]['total_ops'] for s in seeds)/sum(S[d,b,s]['total_ops'] for s in seeds)
    fs=[f for (dd,aa,f) in fam if dd==d and aa==a]; y=[100*(st.mean(fam[d,a,f])-st.mean(fam[d,b,f])) for f in fs]
    print(f'{d:12s} {a} - {b}: {m:+.2f} points [{m-h:+.2f}, {m+h:+.2f}] over seeds, better {sum(v>1e-9 for v in x)} worse {sum(v<-1e-9 for v in x)} | all operations {ops:.3f}x | task families better {sum(v>1e-9 for v in y)} worse {sum(v<-1e-9 for v in y)} of {len(y)} {note}')
print('\nFigures as reported'); T,G,L='StrEditDSL','Grid2DDSL','LogicCircDSL'
cmp(T,'G3_IMPROVED_DISC','G2_FLAT_LIB'); cmp(G,'G6_ZERO_SHOT','G0_EQ_LEDGER_G6'); cmp(T,'G5_COMPOUND','G4_META_EVAL'); cmp(T,'G5_COMPOUND','G3_IMPROVED_DISC'); cmp(L,'G6_ZERO_SHOT','G0_EQ_LEDGER_G6'); cmp(L,'G6_ZERO_SHOT','G6_NO_META_EVAL')
print('\nAgainst plain search with duplicate removal and no learning, from the same files (its operations are not matched)')
cmp(T,'G3_IMPROVED_DISC','G0_OE_ONLY'); cmp(T,'G2_FLAT_LIB','G0_OE_ONLY'); cmp(G,'G6_ZERO_SHOT','G0_OE_ONLY')
