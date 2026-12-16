# Figures for "Two predictions on the subtraction game D.U.D.E.N.E.Y.".
import pathlib
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
INK="#162e43"; TEAL="#076b67"; AMBER="#c2780a"; SOFT="#58687a"; GREY="#c9d1d8"
plt.rcParams.update({"font.family":"DejaVu Sans","axes.edgecolor":INK,"axes.labelcolor":INK,
    "xtick.color":INK,"ytick.color":INK,"text.color":INK,"axes.spines.top":False,"axes.spines.right":False})
out=pathlib.Path(__file__).parent

def pearls(Y,N):
    """Losing positions (no initial ban) via recurrence (1): a in W(n) iff W(n-a) is a subset of {a}."""
    W=[]; P=[]
    for n in range(N+1):
        s=[a for a in range(1,min(Y,n)+1) if not W[n-a] or W[n-a]==[a]]
        W.append(s)
        if not s: P.append(n)
    return P
def gaps(Y,count):
    P=pearls(Y,(count+2)*(Y+3)); return [b-a for a,b in zip(P,P[1:])][:count]
def v2(n):
    k=0
    while n%2==0: n//=2; k+=1
    return k

# Figure 1: the first 24 gaps for every cap Y = 1..63
YMAX,G=63,24
fig,ax=plt.subplots(figsize=(9,8.5),dpi=160)
for Y in range(1,YMAX+1):
    E=Y+1; D=Y+2
    gs=gaps(Y,G)
    for i,g in enumerate(gs):
        c=TEAL if g==E else AMBER if g==D else GREY
        ax.add_patch(Rectangle((i,Y-0.43),0.92,0.86,color=c,lw=0))
    allE=bool(gs) and all(g==E for g in gs)
    assert allE==(v2(E)%2==0) or Y==1, Y   # Theorem 1 on this range (Y=1 has a single losing position)
    if allE: ax.plot(G+0.6,Y,"o",color=TEAL,ms=3)
ax.set_xlim(0,G+1.2); ax.set_ylim(YMAX+0.8,0.2)
ax.set_xlabel("gap number (from the empty heap)"); ax.set_ylabel("move cap Y")
ax.set_yticks([1,3,7,11,15,23,31,47,63])
fig.suptitle("Gaps between losing positions: E = Y+1 (teal), D = Y+2 (amber)",x=0.07,ha="left",fontweight="bold",fontsize=11)
fig.text(0.07,0.935,"Dots mark rows where every gap is E: exactly the caps where the power of two dividing Y+1 is even (Theorem 1).",fontsize=8,color=SOFT)
fig.tight_layout(rect=(0,0,1,0.93)); fig.savefig(out/"fig1_gap_grid.png"); plt.close(fig)

# Figure 2: the long-period family E = 2^(2k+1), three periods each
fam=[(2,31),(3,127),(4,511)]
fig,axs=plt.subplots(len(fam),1,figsize=(9,3.6),dpi=160,sharex=False)
for ax,(k,Y) in zip(axs,fam):
    E=Y+1; D=Y+2; gs=gaps(Y,3*(k+1))
    x=0
    for g in gs:
        c=AMBER if g==D else TEAL if g==E else GREY
        ax.add_patch(Rectangle((x,0),g*0.98,1,color=c,lw=0))
        ax.text(x+g/2,0.5,"D" if g==D else "E" if g==E else str(g),ha="center",va="center",color="white",fontsize=8,fontweight="bold")
        x+=g
    ax.set_xlim(0,x); ax.set_ylim(0,1); ax.set_yticks([]); ax.spines["left"].set_visible(False)
    ax.set_ylabel(f"Y = {Y}\nk = {k}",rotation=0,ha="right",va="center",fontsize=9)
    ax.tick_params(axis="x",labelsize=7)
    assert gs==([D]+[E]*k)*3, (Y,gs)
axs[-1].set_xlabel("heap size (beans)")
axs[0].set_title("For Y+1 = 2^(2k+1) the gaps repeat as D followed by k copies of E (Theorem 2)",loc="left",fontweight="bold",fontsize=10)
fig.tight_layout(); fig.savefig(out/"fig2_long_periods.png"); plt.close(fig)
print("ok")

# Figure 0: where the losing positions sit for three caps
fig,axs=plt.subplots(3,1,figsize=(9.5,4.2),dpi=160,sharex=True)
for ax,Y in zip(axs,(3,7,31)):
    E,D=Y+1,Y+2; P=[p for p in pearls(Y,200) if p<=200]
    ax.axhline(0,color=GREY,lw=1.2,zorder=1)
    for a,b in zip(P,P[1:]):
        ax.plot([a,b],[0,0],color=TEAL if b-a==E else AMBER,lw=4,solid_capstyle="butt",zorder=2)
    ax.scatter(P,[0]*len(P),s=28,color=INK,zorder=3)
    ax.set_yticks([]); ax.spines["left"].set_visible(False); ax.set_ylim(-1,1)
    ax.text(-4,0,f"take 1 to {Y}",ha="right",va="center",fontsize=10,fontweight="bold")
    ax.text(203,0.45,f"E = {E}, D = {D}",ha="right",va="bottom",fontsize=8.5,color=SOFT)
axs[-1].set_xlim(0,203); axs[-1].set_xlabel("pile size  (dots: the player to move loses)")
fig.suptitle("Losing pile sizes: teal gaps have length E = cap + 1, amber gaps have length D = cap + 2",
             x=0.02,ha="left",fontweight="bold",fontsize=11)
fig.tight_layout(rect=(0.09,0,1,0.95)); fig.savefig(out/"fig0_number_lines.png"); plt.close(fig)
print("fig0 ok", pearls(3,40), pearls(7,60))
