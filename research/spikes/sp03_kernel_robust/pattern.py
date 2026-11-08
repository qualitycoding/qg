"""Compute, from SP-03 output, every k <= 20 where z(k) = 2(k+1) and where z(k) = (k+1)^2.
Usage: python research/spikes/sp03_kernel_robust/pattern.py > research/spikes/sp03_kernel_robust/pattern.out"""
import json
sp = json.load(open("research/spikes/sp03_kernel_robust/out.json"))
ks = sorted(int(k) for k in sp)
print("k with z(k) == 2(k+1):", [k for k in ks if sp[str(k)]["ker_dim"] == 2 * (k + 1)])
print("k with z(k) == (k+1)^2:", [k for k in ks if sp[str(k)]["ker_dim"] == (k + 1) ** 2])
print("min separation:", min(v["separation"] for v in sp.values() if v["separation"]))
