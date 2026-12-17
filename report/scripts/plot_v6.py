"""Short, print-sized v6 figures, drawn only from the pinned source snapshots."""
import json
import sys
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import Normalize
from matplotlib.cm import ScalarMappable
import numpy as np
from PIL import Image
import pymupdf

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"scripts"))
import pull_numbers as p
BLUE="#2166ac"; LIGHT_BLUE="#67a9cf"; DARK="#4d4d4d"; GREY="#999999"
ORANGE="#d95f02"; LIGHT_ORANGE="#fdb863"; GREEN="#1b7837"
plt.rcParams.update({"font.family":"DejaVu Sans","font.size":8,"axes.titlesize":9,"axes.labelsize":8,
                     "xtick.labelsize":7,"ytick.labelsize":7,"legend.fontsize":7,"pdf.fonttype":42,
                     "axes.spines.top":False,"axes.spines.right":False})
OUT=ROOT/"v6/figures";OUT.mkdir(parents=True,exist_ok=True)
def save(fig,name):
    fig.savefig(OUT/(name+".pdf"),metadata={"CreationDate":None,"ModDate":None})
    plt.close(fig)
def style(ax):
    ax.grid(axis="y",color=".9",linewidth=.4);ax.set_axisbelow(True)
def intervals(ax,x,rows,key,label,color,marker,ls="-"):
    v=np.array([p.floats(r[key])[:3] for r in rows])
    ax.errorbar(x,v[:,0],yerr=[v[:,0]-v[:,1],v[:,2]-v[:,0]],color=color,marker=marker,
                markersize=3,lw=.9,ls=ls,capsize=1.5,label=label)

def render():
    data=json.loads((ROOT/"data/v6_plot_data.json").read_text())
    fig,axes=plt.subplots(1,2,figsize=(6.5,4.0/2.54),sharey=True)
    order=["n1","n8","s2","s4","s8"]
    for ax,model in zip(axes,("vggt","pi3")):
        for subset,label,color,marker,ls in [("static","Static cars",ORANGE,"o","-"),("moving","Moving cars",LIGHT_ORANGE,"s","--")]:
            rr=[r for r in data["temporal"] if r["model"]==model and r["subset"]==subset]
            rr.sort(key=lambda r:order.index(r["variant"]))
            assert len(rr)==5
            intervals(ax,[0,.58,1.17,2.33,4.67],rr,"R@2 %",label,color,marker,ls)
        ax.set(title="VGGT" if model=="vggt" else "Pi3",xlabel="History span (s)",xticks=[0,1,2,3,4],ylim=(20,90));style(ax)
    axes[0].set_ylabel("Car R@2 (%)")
    fig.legend(*axes[0].get_legend_handles_labels(),loc="upper center",ncol=2,frameon=False,bbox_to_anchor=(.53,1.02))
    fig.subplots_adjust(left=.08,right=.99,bottom=.25,top=.72,wspace=.13);save(fig,"temporal")

    rr=p.tables(data["range_source"])[0][1]
    fig,axes=plt.subplots(1,2,figsize=(6.5,4.0/2.54),sharey=True)
    methods=[("Metric3D_primary150","Metric3D v2 + head",BLUE,"o","-"),("head150","UniDepth V2 + head",LIGHT_BLUE,"s","--"),
             ("pgd_R1","PGD",DARK,"^","-"),("fcos3d_R1","FCOS3D",GREY,"D",":")]
    for ax,cls in zip(axes,("car","pedestrian")):
        bins=["0-10","10-20","20-30","30-40"]+(["40+"] if cls=="car" else [])
        for method,label,color,marker,ls in methods:
            rows=[next(r for r in rr if r["method"]==method and r["class"]==cls and r["range m"]==b) for b in bins]
            intervals(ax,np.arange(len(bins)),rows,"R@2",label,color,marker,ls)
        labels=["0–10","10–20","20–30","30–40"]+(["40–50"] if cls=="car" else [])
        ax.set(title="Cars" if cls=="car" else "Pedestrians",xlabel="Object range (m)",xticks=range(len(bins)),xticklabels=labels,ylim=(35,103));style(ax)
    axes[0].set_ylabel("R@2 (%)")
    fig.legend(*axes[0].get_legend_handles_labels(),loc="upper center",ncol=4,frameon=False,bbox_to_anchor=(.53,1.02),columnspacing=1)
    fig.subplots_adjust(left=.08,right=.99,bottom=.25,top=.72,wspace=.13);save(fig,"range")

    curves=json.loads((ROOT/"data/sources"/data["precision_recall_source"]).read_text())["plot"]
    corrected=json.loads((ROOT/"data/sources"/data["detector_precision_recall_source"]).read_text())["plot"]
    # Preserve all three pipeline curves; replace only the detector protocol.
    curves.update({key:corrected[key+"/nms_front"] for key in ("pgd","fcos3d")})
    fig,axes=plt.subplots(1,2,figsize=(6.5,4.5/2.54),sharey=True)
    methods=[("Metric3D_150","Metric3D v2, 150 scenes",BLUE,"-"),("Metric3D_700","Metric3D v2, 700 scenes",BLUE,"--"),
             ("UniDepth_H_150","UniDepth V2, 150 scenes",LIGHT_BLUE,"-."),("pgd","PGD",DARK,"-"),("fcos3d","FCOS3D",GREY,":")]
    for ax,cls in zip(axes,("car","pedestrian")):
        for method,label,color,ls in methods:
            r=curves[method][cls];ax.plot(r["recall"],r["precision"],color=color,ls=ls,lw=1,label=label)
        ax.set(title="Cars" if cls=="car" else "Pedestrians",xlabel="Recall within 2 m",xlim=(0,1),ylim=(0,1.02));style(ax)
    axes[0].set_ylabel("Precision within 2 m")
    fig.legend(*axes[0].get_legend_handles_labels(),loc="upper center",ncol=3,frameon=False,bbox_to_anchor=(.53,1.04),columnspacing=1)
    fig.subplots_adjust(left=.08,right=.99,bottom=.22,top=.65,wspace=.13);save(fig,"pr")

    pixels=np.asarray(Image.open(ROOT/"data/sources"/data["diagnosis_source"]).convert("RGB"))
    fig,axes=plt.subplots(1,4,figsize=(6.5,3.2/2.54))
    for ax,row,title in zip(axes,[0,1,2,4],["Image","Frozen model","First recipe","Corrected recipe"]):
        top=47+row*501;ax.imshow(pixels[top:top+300,33:828]);ax.set_title(title,pad=3);ax.axis("off")
    cax=fig.add_axes([.32,.23,.36,.055])
    cb=fig.colorbar(ScalarMappable(norm=Normalize(*data["diagnosis_limits"]),cmap="viridis"),cax=cax,orientation="horizontal")
    cb.ax.tick_params(labelsize=7,pad=1,length=2)
    fig.text(.5,.015,"Depth (m)",ha="center",fontsize=7)
    fig.subplots_adjust(left=0,right=1,bottom=.36,top=.85,wspace=.02);save(fig,"rings")
    # The final S13 figures are copied with sync_v6_media.py, not recomputed here.

def raster_clip(path,rect,dpi=180):
    d=pymupdf.open(path);pix=d[0].get_pixmap(clip=pymupdf.Rect(rect),matrix=pymupdf.Matrix(dpi/72,dpi/72))
    a=np.frombuffer(pix.samples,np.uint8).reshape(pix.height,pix.width,pix.n)[:,:,:3].copy();d.close();return a

def standins():
    # Temporary v4 excerpts are disclosed in their captions. No centres are recomputed.
    src=ROOT/"figures/s13_v4/stage_pipeline.pdf"
    fig,axes=plt.subplots(1,3,figsize=(6.5,5.5/2.54))
    for ax,rect,title in zip(axes,[(12,51,190,152),(12,169,190,270),(243,51,449,272)],
                             ["Image and masks","Metric depth","Surface points and centres"]):
        a=raster_clip(src,rect)
        if ax is axes[2]:
            ax.imshow(a,extent=(-30,30,0,60));ax.set(xlabel="Lateral (m)",ylabel="Forward (m)",xticks=[-30,0,30],yticks=[0,30,60])
        else:ax.imshow(a);ax.axis("off")
        ax.set_title(title,fontsize=8,pad=3)
    fig.text(.5,.015,"UniDepth V2 with oracle masks; diagnostic estimates shown for context",ha="center",fontsize=7)
    fig.subplots_adjust(left=.01,right=.985,bottom=.19,top=.88,wspace=.29);save(fig,"stages_standin")
    src=ROOT/"figures/s13_v4/end_to_end.pdf"
    fig,axes=plt.subplots(2,3,figsize=(6.5,7/2.54),gridspec_kw={"height_ratios":[.57,1]})
    # Original v4 layout: day, night, rain. Display day, rain, night in the new row order.
    for col,(row,title) in enumerate([(0,"Day"),(2,"Rain"),(1,"Night")]):
        offset=row*234.6
        axes[0,col].imshow(raster_clip(src,(12,52+offset,244,166+offset)))
        axes[0,col].set_title(title,fontsize=8,pad=2);axes[0,col].axis("off")
        axes[1,col].imshow(raster_clip(src,(285,52+offset,449,205+offset)),extent=(-30,30,0,60))
        axes[1,col].set(xlabel="Lateral (m)",xticks=[-30,0,30],yticks=[0,30,60])
        if col==0:axes[1,col].set_ylabel("Forward (m)")
    fig.subplots_adjust(left=.06,right=.99,bottom=.16,top=.92,hspace=.08,wspace=.23);save(fig,"gallery_standin")

if __name__=="__main__":render()
