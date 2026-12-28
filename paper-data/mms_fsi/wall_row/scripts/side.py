import numpy as np,re
def L(d,p): return np.loadtxt("side/%s/postProcessing/0/solidPointDisplacement_%s.dat"%(d,p),comments="#")
import csv
f="s4f/tutorials/fluidSolidInteraction/collapsibleChannel/verification/reference/collapsibleChannel_oomph_reference.csv"
r=np.array([[float(x) for x in l.split(",")] for l in open(f) if l[0] in "-0123456789"])
def it(d): 
    s=open("side/%s/log.solids4Foam"%d,errors="replace").read(); st=re.split(r"\nTime = ",s)[1:]
    n=[len(re.findall(r"FSI relative residual1 norm for interface \d+:",x)) for x in st]; return "iterations mean %.2f max %d"%(np.mean(n),max(n))
for c in("coll-iqnils","coll-robin"):
    for q,k in(("wallQuarter",1),("wallMid",2),("wallThreeQuarter",3)):
        a,b=L(c+"-off",q),L(c+"-on",q); R=np.interp(a[:,0],r[:,0],r[:,k]); amp=abs(R).max()
        print(c,q,"max change %.3f%% RMS %.3f%% of peak | RMS error against oomph-lib: off %.3f%% on %.3f%% | peak off %.5f on %.5f ref %.5f"%(100*abs(b[:,2]-a[:,2]).max()/amp,100*np.sqrt(((b[:,2]-a[:,2])**2).mean())/amp,100*np.sqrt(((a[:,2]-R)**2).mean())/amp,100*np.sqrt(((b[:,2]-R)**2).mean())/amp,abs(a[:,2]).max(),abs(b[:,2]).max(),amp))
    print("   off",it(c+"-off"),"| on",it(c+"-on"))
for c in("ring-movingWallPressure","ring-robin"):
    a,b=L(c+"-off","pointDispX"),L(c+"-on","pointDispX"); print(c,"max change %.2e of the amplitude"%(abs(b[:,1]-a[:,1]).max()/abs(a[:,1]).max()),"off",it(c+"-off"),"on",it(c+"-on"))
