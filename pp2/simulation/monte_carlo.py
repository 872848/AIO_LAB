import time
import random
import math
from multiprocessing import Pool, cpu_count

def pi_monte_carlo_seq(n):
    inside = 0
    start = time.time()
    for _ in range(n):
        x = random.random()
        y = random.random()
        if x*x + y*y <= 1.0:
            inside += 1
    pi = 4 * inside / n
    return {'pi': pi, 'n': n, 'time': time.time()-start}

def _worker_count(k):
    inside = 0
    for _ in range(k):
        x = random.random()
        y = random.random()
        if x*x + y*y <= 1.0:
            inside += 1
    return inside

def pi_monte_carlo_mp(n, processes=None):
    processes = processes or cpu_count()
    start = time.time()
    # split work
    chunk = n // processes
    sizes = [chunk]*processes
    sizes[0] += n - sum(sizes)  # remainder to first
    with Pool(processes) as p:
        results = p.map(_worker_count, sizes)
    inside = sum(results)
    pi = 4 * inside / n
    return {'pi': pi, 'n': n, 'processes': processes, 'time': time.time()-start}

# Adaptive Monte Carlo: simple heuristic that suggests increasing samples when variance high
def adaptive_monte_carlo(target_error=1e-3, max_iter=10, base_n=10000):
    history = []
    n = base_n
    for i in range(max_iter):
        r = pi_monte_carlo_seq(n)
        history.append(r)
        # crude error estimate: |pi - 3.14159|
        err = abs(r['pi'] - math.pi)
        if err < target_error:
            break
        n *= 2  # double samples if not good
    return {'history': history, 'final': history[-1], 'iterations': i+1}
