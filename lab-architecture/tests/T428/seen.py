# T428 note: where LP2's already printed even count (1,446, T424/T427) falls among books on LP2's own word lengths. Not a new measure.
import numpy as np, t428 as A
from multiprocessing import Pool
if __name__ == '__main__':
    with Pool(4) as p:
        for m, nm in ((0, 'FLAG'), (1, 'KEEP')): x = np.array(p.map(A.j2, [(m, s) for s in range(5000, 7000)], chunksize=25))[:, 0]; print(nm, 'even words median', np.median(x), '| as low as 1446:', (x <= 1446).sum(), '| as high:', (x >= 1446).sum(), 'of 2000')
