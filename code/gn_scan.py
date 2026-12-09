import growing_nu as g
from multiprocessing import Pool
def run(ab):
    al, b = ab
    M = g.make([0.68, 0.02236, 0.1205, al, b])
    return al, b, M.ok, (float(M.sum_today*1e3) if M.ok else None)
if __name__ == '__main__':
    with Pool(2) as p:
        for r in p.map(run, [(10,200),(10,300),(10,500),(5,100)]): print(r, flush=True)
