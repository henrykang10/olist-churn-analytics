"""Render a standalone visual check of the segment counts."""
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

root = Path(__file__).resolve().parent
df = pd.read_csv(root / "segments.csv")
ink = "#183750"
fig = plt.figure(figsize=(14,8), facecolor="#f5f8fb")
fig.text(.04,.916,"Olist   /   Customer segments",fontsize=26,color=ink,weight="bold")
fig.text(.96,.92,"BRAZIL    •    29 AUG 2018",ha="right",color="#187065",weight="bold",size=13)
fig.text(.04,.85,"Older higher spenders made up 35% of customers and accounted for 62% of payments.",color=ink,size=17)
for i,row in enumerate([["Segment","Buyers","Median days","Avg. orders","Median BRL","Payments (BRL)"]]+[
    [r.Segment,f"{r.Customers:,}",f"{r.MedianDays:.0f}",f"{r.MeanOrders:.2f}",f"{r.MedianBRL:.2f}",f"{r.Payments:,.2f}"]
    for r in df.itertuples()]):
    for j,val in enumerate(row):
        fig.text([.04,.35,.49,.63,.78,.96][j],.76-.058*i,val,ha="right" if j else "left",
                 fontsize=13,weight="bold" if not i or not j else "normal",color=ink if i else "#187065")
colors=["#b7c7d5","#4186ad","#00665d"]
for j,(key,title,legend) in enumerate([("R","Recency in days",["181+","91–180","0–90"]),
    ("F","Orders",["1","2","3+"]),("M","Spend in BRL",["≤100",">100 to 200",">200"])]):
    ax=fig.add_axes([.206+j*.257,.173,.23,.244],facecolor="none")
    left=0
    for k in range(3):
        shares=df[key+str(k+1)]/df.Customers
        ax.barh(range(4),shares,left=left,color=colors[k],label=legend[k],height=.69)
        for y,p in enumerate(shares):
            if p>.14:
                ax.text((left[y] if k else 0)+p/2,y,f"{p:.0%}",ha="center",va="center",color="white" if k else ink,weight="bold")
        left=left+shares
    ax.set(xlim=(0,1),xticks=[],yticks=range(4),yticklabels=df.Segment if not j else [""]*4)
    ax.invert_yaxis()
    ax.spines[:].set_visible(False)
    ax.tick_params(length=0,pad=12,labelsize=12,colors=ink)
    ax.set_title(title,loc="left",color=ink,weight="bold",pad=9,fontsize=14)
    ax.legend(ncol=3,loc="upper left",bbox_to_anchor=(0,0),frameon=False,handlelength=1,columnspacing=1.1)
fig.text(.04,.048,"Olist public data   /   93,358 buyers   •   96,478 delivered orders   •   Percentages are within each segment and rounded.",size=12,color=ink)
fig.savefig(root / "segments.png",dpi=125)
