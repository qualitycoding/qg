"""Run a command and append its CPU time to logs/cpu_hours.tsv.
Usage: python tools/timed.py <label> -- <command...>
Prints the child's exit code and CPU seconds (user+sys of children); exits with the child's exit code."""
import os, resource, subprocess, sys, time, datetime
label = sys.argv[1]; cmd = sys.argv[sys.argv.index("--") + 1:]
t0 = time.time(); r = subprocess.run(cmd); wall = time.time() - t0
ru = resource.getrusage(resource.RUSAGE_CHILDREN); cpu = ru.ru_utime + ru.ru_stime
os.makedirs("logs", exist_ok=True)
new = not os.path.exists("logs/cpu_hours.tsv")
with open("logs/cpu_hours.tsv", "a") as f:
    if new: f.write("utc\tlabel\texit\twall_s\tcpu_s\tcpu_h\n")
    f.write(f"{datetime.datetime.now(datetime.timezone.utc).isoformat()}\t{label}\t{r.returncode}\t{wall:.1f}\t{cpu:.1f}\t{cpu/3600:.4f}\n")
total = sum(float(l.split("\t")[5]) for l in open("logs/cpu_hours.tsv").read().splitlines()[1:])
print(f"[timed] {label}: exit={r.returncode} cpu={cpu:.1f}s total_cpu_h={total:.3f}")
sys.exit(r.returncode)
