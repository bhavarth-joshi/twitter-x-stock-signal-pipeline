import numpy as np
from sklearn.utils import resample

def composite_signal(sentiments, engagements, weights=(0.6, 0.4), bootstrap_iters=200):
    s = np.array(sentiments) if len(sentiments) else np.array([0.0])
    e = np.array(engagements) if len(engagements) else np.array([0.0])
    signal = weights[0]*s + weights[1]*e
    boot = []
    for _ in range(bootstrap_iters):
        b = resample(signal, replace=True, n_samples=len(signal))
        boot.append(b.mean())
    lo, hi = np.percentile(boot, [2.5, 97.5])
    return float(signal.mean()), (float(lo), float(hi))
