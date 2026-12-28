import csv,glob,numpy as np,sys
D={}
for f in glob.glob("sx/*.csv"):
    for r in csv.DictReader(open(f)): D[(r["label"],r["quantity"],int(r["n"]))]=(float(r["L2_extrap"]),float(r["Linf_extrap"]))
for s in sorted({k[0] for k in D}):
    if s not in ("V-R","V-A","K-R","K-A","KF-R","KF-A","K2-R"): continue
    for q in ("U","p","D","Us","intTrac"):
        v=np.array([D[s,q,n] for n in (16,32,64,128) if (s,q,n) in D]); o=np.log2(v[:-1]/v[1:]); print("%-5s %-8s L2 %s | orders %s | Linf %s orders %s"%(s,q," ".join("%.3e"%x for x in v[:,0]),o[:,0].round(2),"%.2e"%v[-1,1],o[:,1].round(2)))
