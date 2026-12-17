"""Recompute the Stream V2 and RSI-SO-1 headline figures from the published raw rows. Standard library only.
usage: recheck.py FOLDER   (FOLDER = CAIN42_HDA1_RSI_MISSION_2026-12-11 of cain42-hda1-stream-v2-rsi-evidence, commit 3e52611)"""
import json,sys,statistics as st,random
F=sys.argv[1]; T={29:2.0452,19:2.0930}
v=json.load(open(F+'/CAIN_COMPUTE_MATCHED_COMPARISONS.json'))['confirmatory']['raw_rows']; s=json.load(open(F+'/CAIN_SECOND_ORDER_RSI_RESULTS.json'))['raw_rows']
def tab(R,n): 
    d={}
    for r in R: assert r['seed'] not in d.setdefault(r[n],{}); d[r[n]][r['seed']]=r
    return d
V,S=tab(v,'name'),tab(s,'arm')
def cmp(D,a,b,k,tasks=None):
    seeds=sorted(D[a]); assert seeds==sorted(D[b]); x=[D[a][i][k]-D[b][i][k] for i in seeds]; n=len(x); m=st.mean(x); h=T[n-1]*st.stdev(x)/n**.5
    ops=st.mean(D[a][i]['full_ops'] for i in seeds)/st.mean(D[b][i]['full_ops'] for i in seeds)
    print(f"{a} - {b} | {k} | {m:+.4f} [{m-h:+.4f}, {m+h:+.4f}] | compute {ops:.4f}x | better in {sum(y>1e-9 for y in x)}, worse in {sum(y<-1e-9 for y in x)} of {n}"+(f" | = {m*tasks:+.2f} of {tasks} tasks" if tasks else ''))
A,TR='final_all_solve_rate','transfer_dynamic_rate'; M='STREAM_V2_FULL_M3'
print('STREAM V2, 30 seeds, the 30 tasks it trained on')
for b in('HUMAN_M3','STREAM_V2_NO_INVENTION','EXISTING_AI_SG_M6','STREAM_V2_RANDOMIZED'): cmp(V,M,b,A,30)
print('\nSTREAM V2, the 10 separate transfer tasks')
for b in('HUMAN_M3','STREAM_V2_NO_INVENTION','EXISTING_AI_SG_M6'): cmp(V,M,b,TR,10)
print('\nRSI-SO-1, 20 seeds')
for b in('FIRST_ORDER_STATIC_META','FROZEN_M0_EQUAL_COMPUTE','RANDOM_META_EQUAL_COMPUTE','HUMAN_DESIGNED_META','NO_INHERITANCE_ABLATION'): cmp(S,'SECOND_ORDER_RSI',b,A)
for b in('INHERITANCE_ONLY_FROZEN_M','FROZEN_M0_EQUAL_COMPUTE','NO_INHERITANCE_ABLATION','FIRST_ORDER_STATIC_META'): cmp(S,'SECOND_ORDER_RSI',b,'pure_mech_gen4_solve')
for b in('FROZEN_M0_EQUAL_COMPUTE',): cmp(S,'SECOND_ORDER_RSI',b,TR,10)
print('\nRSI-SO-1, same-start test: each improver upgrades the same original engine once')
cmp(S,'SECOND_ORDER_RSI','FIRST_ORDER_STATIC_META','cold_start_p_final_solve')
o=[st.mean(S[a][i]['cold_start_p_final_ops'] for i in S[a]) for a in('SECOND_ORDER_RSI','FIRST_ORDER_STATIC_META')]; print(f'operations in that one upgrade: {o[0]:.1f} against {o[1]:.1f} ({o[0]/o[1]:.3f}x); the cost of making the changed improver is not included')
