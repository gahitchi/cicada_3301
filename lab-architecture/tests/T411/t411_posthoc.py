# T411 post-hoc addition (NOT frozen): lower tail of statistic a, since English inside-sentence neighbours alternate short/long
exec(open('t411.py').read().split("print('LP1 words'")[0])
N=np.array([stats(rng.permutation(L1),S1) for _ in range(1000)]); lo=np.quantile(N[:,0],.025)
a0,_=stats(L1,S1); print(f'V1 a 2.5th {lo:+.3f}; LP1 unscrambled a {a0:+.3f}: shuffles <= it {(N[:,0]<=a0).sum()}/1000')
S=np.array([stats(v2(L1),S1) for _ in range(300)]); print(f'V2 below 2.5th: {(S[:,0]<lo).sum()}/300')
