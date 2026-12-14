"""The v6 float selection. Old reporting artifacts remain available but inactive."""
import json
import re
from pathlib import Path


def extend(api, plot):
    root, data = api["ROOT"], api["DATA"]
    number, metric, floats, tables = (api[k] for k in ("number", "metric", "floats", "tables"))
    dest = root / "v6/tables"
    dest.mkdir(parents=True, exist_ok=True)
    def n(value, path, selector, name=None):
        return number(str(value), path, selector, name)
    def m(value, path, selector, digits=1):
        return metric(str(value), path, selector, digits=digits)
    def small_ci(value, path, selector):
        v = floats(value)
        assert len(v) >= 3
        return n(r"\vSixCI{"+f"{v[0]:.1f}"+"}{"+f"{v[1]:.1f}"+"}{"+f"{v[2]:.1f}"+"}", path, selector)
    config_path="remote/runs/s10/producer_replay/detector_config.json"
    config=json.loads((data/"sources"/config_path).read_text())
    vocabulary=[key.replace("_"," ") for key in config["thresholds"]]
    n(", ".join(vocabulary[:-1])+", and "+vocabulary[-1],config_path,"names prompt vocabulary, checked against frozen detector code","vSixPromptVocabulary")
    n(config["thresholds"]["car"][1],config_path,"frozen car text cutoff","wxTextCar")
    n(config["thresholds"]["pedestrian"][1],config_path,"frozen pedestrian text cutoff","wxTextPed")
    n(config["nms"],config_path,"class-aware NMS overlap cutoff","wxNms")
    def tab(filename, label, caption, head, rows, align, notes="", spacing=4):
        text=[r"\begin{table}[t]\centering\small\setlength{\tabcolsep}{"+str(spacing)+"pt}",
              r"\caption{"+caption+"}",r"\label{"+label+"}",r"\begin{tabular}{@{}"+align+r"@{}}\toprule",
              *head,r"\midrule",*[" & ".join(r)+r" \\" for r in rows],r"\bottomrule\end{tabular}"]
        if notes:text += [r"\par\smallskip\begin{minipage}{\linewidth}\footnotesize "+notes+r"\end{minipage}"]
        text += [r"\end{table}"]
        (dest/(filename+".tex")).write_text("\n".join(text)+"\n",encoding="utf-8",newline="\n")

    def count(value,path,selector):return n(f"{int(value):,}",path,selector)
    # Training rows describe declared image pools, including empty eligible images.
    sp="docs/results/s1/labelled/val/planner_sync.md"
    counts=tables(sp)[0][1]
    train=next(r for r in counts if r["set"]=="traincal")
    val=next(r for r in counts if r["set"]=="val")
    rows=[]
    curve_path="docs/results/s10/learning_curve/README.md"
    curve=tables(curve_path)[0][1]
    def nonempty(scenes):
        r=next(r for r in curve if r["selected train scenes"]==str(scenes))
        return count(r["nonempty train clips"],curve_path,str(scenes)+"/nonempty train clips")
    for r,what in [(train,"Heads, smaller pool"),(val,"nuScenes evaluation")]:
        front=next(rows for heading,rows in tables("docs/results/g1/README.md") if heading=="CAM_FRONT_reference")
        overall=next(row for row in front if row["method"]=="M0" and row["class"]=="overall")
        active=nonempty(150) if r is train else count(overall["N images with objects"],"docs/results/g1/README.md","CAM_FRONT_reference/M0/overall/N images with objects")
        rows.append([count(r["scenes"],sp,r["set"]+"/scenes"),count(r["clips/reference images"],sp,r["set"]+"/references")+"~("+active+")",
                     count(r["scored cars"],sp,r["set"]+"/cars"),count(r["scored pedestrians"],sp,r["set"]+"/pedestrians"),what])
    cp="docs/results/g1/K_multicamera_head.md"
    r=next(r for r in tables(cp)[1][1] if r["head"]=="a700")
    rows.insert(1,[count(r["N scenes"],cp,"sampled front pool/scenes"),count(r["N images"],cp,"sampled front pool/reference images")+"~("+nonempty(700)+")",
                   count(r["N cars"],cp,"sampled front pool/cars"),count(r["N pedestrians"],cp,"sampled front pool/pedestrians"),"Heads, larger pool"])
    gp="docs/results/g1/README.md"
    gr=tables(gp)
    kr=next(rr for h,rr in gr if h=="KITTI")
    kc=next(r for r in kr if r["method"]=="M0" and r["class"]=="car")
    kp=next(r for r in kr if r["method"]=="M0" and r["class"]=="pedestrian")
    inv="remote/runs/g1/cohorts/KITTI_val.json"
    kj=json.loads((data/"sources"/inv).read_text())
    ko=next(r for r in kr if r["method"]=="M0" and r["class"]=="overall")
    tp="derived/v6/kitti_train_counts.json";tj=json.loads((data/"sources"/tp).read_text())
    rows.append([count(tj["drives"],tp,"drives"),count(tj["images"],tp,"images")+"~("+count(tj["nonempty"],tp,"nonempty")+")",
                 count(tj["counts"]["car"],tp,"counts/car"),count(tj["counts"]["pedestrian"],tp,"counts/pedestrian"),"KITTI head training"])
    rows.append([count(len(set(kj["clusters"])),inv,"distinct raw-drive IDs"),count(kc["N images"],gp,"KITTI/evaluation images")+"~("+count(ko["N images with objects"],gp,"KITTI/overall/nonempty images")+")",
                 count(kc["N objects"],gp,"KITTI/cars"),count(kp["N objects"],gp,"KITTI/pedestrians"),"KITTI transfer"])
    tab("data","tab:data","Training pools and evaluation sets. nuScenes counts are front-camera scenes; KITTI counts are raw drives. Parentheses count images with eligible objects within each reference-image pool.",
        [r"Scenes / drives & References & Cars & Pedestrians & Use \\"],rows,"rrrrl")

    # Geometry precision is recomputed from the pinned per-object rows.
    geometry_path="derived/v6/geometry_summary.json"
    geometry=json.loads((data/"sources"/geometry_path).read_text())["summary"]
    shared_path="derived/v6/shared_summary.json"
    shared=json.loads((data/"sources"/shared_path).read_text())["summary"]
    shared_models={r["model"] for r in shared}
    def geometry_row(model,label,cite=None):
        source,records=(shared_path,shared) if model in shared_models else (geometry_path,geometry)
        rr=[next(r for r in records if r["model"]==model and r["class"]==cls) for cls in ("car","pedestrian")]
        vals=[m(f'{r["R2"]["value"]} [{r["R2"]["low"]}, {r["R2"]["high"]}]',source,model+"/"+r["class"]+"/R2") for r in rr]
        med=" / ".join(n(f'{r["median"]:.2f}',source,model+"/"+r["class"]+"/median") for r in rr)
        return [label+(r"~\cite{"+cite+"}" if cite else ""),*vals,med]
    old=(root/"tables/clarity_main.tex").read_text(encoding="utf-8")
    def accepted(prefix):
        return next(line.removesuffix(r" \\").split(" & ") for line in old.splitlines() if line.startswith(prefix+" &"))
    main=[]
    def group(text):main.append([r"\midrule\multicolumn{4}{l}{\textit{"+text+r"}}"])
    group("(a) Multi-frame depth, LiDAR-fitted scale and class offset")
    for key,name in (("vggt","VGGT"),("cut3r","CUT3R"),("mast3r","MASt3R (pairs)"),("monst3r","MonST3R (pairs)"),("pi3","Pi3"),("vggt_omega","VGGT-Omega"),("mapanything","MapAnything")):
        main.append(geometry_row(key,name,key))
    group("(b) Single-image metric depth, native scale and class offset")
    main.append(geometry_row("unidepth_v2","UniDepth V2","unidepthv2"))
    vp="docs/results/s16/val_table.md";vr=tables(vp)[0][1]
    def sr(model,cls):return next(r for r in vr if r["model / estimator"]==model and r["class"]==cls and r["range m"]=="0-inf")
    rr=[sr("metric3d_v2__center_prior",cls) for cls in ("car","pedestrian")]
    main.append([r"Metric3D v2~\cite{metric3dv2}",*[m(r["R@2 [CI]"],vp,"metric3d_v2/class offset/"+r["class"]) for r in rr],
                 " / ".join(n(f'{floats(r["median m [CI]"])[0]:.2f}',vp,"metric3d_v2/class offset/median/"+r["class"]) for r in rr)])
    group(r"(c) Frozen metric depth and lifting head (\nTraincalScenes{} scenes)")
    labels={"metric3d_v2":"Metric3D v2","unik3d":"UniK3D","unidepth_v2":"UniDepth V2","da3_metric":"Depth Anything 3 Metric",
            "moge2":"MoGe-2","dav2_metric":"Depth Anything V2 Metric","depthpro":"Depth Pro"}
    for key,label in labels.items():
        cites={"metric3d_v2":"metric3dv2","unidepth_v2":"unidepthv2","da3_metric":"depthanything3","dav2_metric":"depthanything2"}
        label+=r"~\cite{"+cites.get(key,key)+"}"
        if key in ("metric3d_v2","unidepth_v2"):
            main.append(geometry_row({"metric3d_v2":"metric3d_head150","unidepth_v2":"unidepth_head150"}[key],label));continue
        rr=[sr(key+"__head",cls) for cls in ("car","pedestrian")]
        main.append([label,*[m(r["R@2 [CI]"],vp,key+"/head/"+r["class"]) for r in rr],
                     " / ".join(n(f'{floats(r["median m [CI]"])[0]:.2f}',vp,key+"/head/median/"+r["class"]) for r in rr)])
    line=next(line for line in old.splitlines() if line.startswith(r"\textbf{Metric3D v2"))
    r=line.removesuffix(r" \\").split(" & ")
    main.append([r[0],r[3],r[4],r[5]])
    group("(d) Sensor and trained-detector references")
    for name in ("LiDAR in mask, fixed offset","LiDAR in mask, lifting head","PGD, one estimate per object","FCOS3D, one estimate per object"):
        if name=="LiDAR in mask, fixed offset":
            main.append(geometry_row("lidar_oracle","LiDAR in mask, class offset"));continue
        if name.startswith(("PGD","FCOS3D")):
            key="pgd" if name.startswith("PGD") else "fcos3d"
            main.append(geometry_row(key+"_R1",key.upper() if key=="pgd" else "FCOS3D",key));continue
        r=accepted(name);r[0]=r[0].replace("fixed offset","class offset").replace(", one estimate per object", "")
        if name.startswith("PGD"):r[0]+=r"~\cite{pgd}"
        if name.startswith("FCOS3D"):r[0]+=r"~\cite{fcos3d}"
        main.append([r[0],r[3],r[4],r[5]])
    tab("main","tab:main","Oracle-mask localization on full nuScenes validation: one estimate per object. R@2 includes all eligible objects; medians condition on finite estimates.",
        [r"Method & Car R@2 (\%) & Pedestrian R@2 (\%) & Median C / P (m) \\"],main,"lrrr",
        r"Heads use vehicle speed. The \curveScenesHigh{}-scene head omits fitted geometric inputs; detector references select the highest-score centre projecting inside each mask.",spacing=3)

    mp="docs/results/s10/budget/M_metric3d_backbone.md";mt=tables(mp)
    qp="docs/results/s10/budget/Q_front_reference.md";qt=tables(qp)
    qfixed=next(rs for _,rs in qt if rs and "outputs before range/frame" in rs[0])
    methods=[("Metric3D_150",r"Metric3D v2 (\nTraincalScenes{} scenes)"),("Metric3D_700",r"Metric3D v2 (\curveScenesHigh{} scenes)"),
             ("UniDepth_H_150",r"UniDepth V2 (\nTraincalScenes{} scenes)"),("pgd","PGD"),("fcos3d","FCOS3D")]
    e2e=[];ap=[]
    for key,label in methods:
        source=mp
        pair=[next(r for r in mt[8][1] if r["method"]==key and r["class"]==cls) for cls in ("car","pedestrian")]
        if key in ("pgd","fcos3d"):
            source=qp
            pair=[next(r for r in qfixed if r["method"]==key+"/nms_front" and r["class"]==cls) for cls in ("car","pedestrian")]
            pair=[{**r,"AP.5 %":r["AP.5"],"AP1 %":r["AP1"],"AP2 [95%]":r["AP2"],"AP4 %":r["AP4"],
                   "R/P.7 %":f'{floats(r["R/P.7"])[0]:.1f}'} for r in pair]
        e2e.append([label,*[m(r[k],source,"selected/"+key+("/nms_front" if source==qp else "")+"/"+r["class"]+"/"+k) for r in pair for k in ("AP2 [95%]","R/P.7 %")]])
        for r in pair:
            ap.append([label,r["class"],*[m(r[k],source,"selected/"+key+("/nms_front" if source==qp else "")+"/"+r["class"]+"/"+k) for k in ("AP.5 %","AP1 %","AP2 [95%]","AP4 %")]])
    tab("e2e","tab:e2e",r"End-to-end localization with real detector masks at the training-selected box threshold \frThreshold{}. AP intervals are scene-bootstrap; fixed-precision recalls are point estimates.",
        [r" & \multicolumn{2}{c}{Cars} & \multicolumn{2}{c}{Pedestrians} \\",r"\cmidrule(lr){2-3}\cmidrule(lr){4-5}",
         r"Method & AP at \adRecallTolerance{} m & $R/P_{\cgPrecisionHigh}$ & AP at \adRecallTolerance{} m & $R/P_{\cgPrecisionHigh}$ \\"],e2e,"lrrrr",spacing=3)
    tab("ap","tab:additional-ap","AP at distance tolerances of 0.5, 1, 2 and 4 metres, percent. Only AP at two metres has supplied intervals; tighter car tolerances favour PGD in point AP.",
        [r"Method & Class & AP0.5 & AP1 & AP2 & AP4 \\"],ap,"llrrrr",spacing=3)

    np="docs/results/s10/budget/N_conditions.json";nj=json.loads((data/"sources"/np).read_text())
    def ci(value):return f'{value["value"]*100:.1f} [{value["low"]*100:.1f}, {value["high"]*100:.1f}]'
    for cls,tag in (("car","conditions"),("pedestrian","pedestrian-weather")):
        rows=[]
        for cond,title in (("day_clear","Day clear"),("rain","Rain"),("night","Night")):
            count=next(r for r in nj["counts"] if r["condition"]==cond)
            dagger=r"$^\dagger$" if count["counts"][cls]<50 else ""
            row=[title,n(count["scenes"],np,cond+"/scenes"),n(count["counts"][cls],np,cond+"/"+cls+"/N")+dagger]
            for method in ("vggt/lidar fixed offset","UniDepth head150","Metric3D head150 primary","PGD R1"):
                r=next(r for r in nj["localization"] if r["condition"]==cond and r["label"]==cls and r["method"]==method)
                row.append(small_ci(ci(r["R2"]),np,cond+"/"+cls+"/"+method+"/R2")+dagger)
            for method in ("Metric3D pipeline150","PGD"):
                if method=="PGD" and cls=="car":
                    weather=next(rs for _,rs in qt if rs and "PGD variant" in rs[0])
                    r=next(r for r in weather if r["condition"]==cond and r["PGD variant"]=="pgd/nms_front")
                    row.append(small_ci(r["PGD AP2 [95%]"],qp,cond+"/car/pgd/nms_front/AP2"));continue
                r=next(r for r in nj["detection"] if r["condition"]==cond and r["label"]==cls and r["method"]==method)
                row.append(small_ci(ci(r["AP2"]),np,cond+"/"+cls+"/"+method+"/AP2")+dagger)
            rows.append(row)
        caption=("Cars" if cls=="car" else "Pedestrians")+r" by scene-description group. Night takes precedence over rain; VGGT uses LiDAR-fitted scale and heads use \nTraincalScenes{} scenes. Night AP estimates are uncertain."
        if cls=="pedestrian":caption+=r" $\dagger$: fewer than \wxDaggerCut{} objects; rain and night are descriptive only."
        tab(tag,"tab:"+tag,caption,[r" & & & \multicolumn{4}{c}{Oracle-mask R@2 (\%)} & \multicolumn{2}{c}{End-to-end AP2 (\%)} \\",
            r"\cmidrule(lr){4-7}\cmidrule(lr){8-9}",r"Condition & Scenes & Objects & VGGT & UniDepth V2 & Metric3D v2 & PGD & Metric3D v2 & PGD \\"],rows,"lrrrrrrrr",spacing=2.5)

    # Official devkit AP is a distinct six-camera protocol, not a front-camera refresh.
    pp="docs/results/s10/budget/P_surround.md";pt=tables(pp)[0][1]
    raw=(data/"sources"/pp).read_text(encoding="utf-8")
    n(f'{int(re.search(r"Full official val:(\d+) samples",raw)[1]):,}',pp,"official validation samples","vSixSurroundSamples")
    surround=[]
    for key,label in [("P1_150",r"Ours, front-camera heads (\nTraincalScenes{} scenes)"),
                      ("P1_700",r"Ours, front-camera heads (\curveScenesHigh{} scenes)"),
                      ("P2",r"Ours, six-camera heads (\nTraincalScenes{} scenes), merged"),
                      ("fcos3d",r"FCOS3D~\cite{fcos3d}"),
                      ("pgd",r"PGD~\cite{pgd}"),
                      ("sparse4dv3",r"Sparse4Dv3~\cite{sparse4dv3}")]:
        pair=[next(r for r in pt if r["method"]==key and r["class"]==cls) for cls in ("car","pedestrian")]
        surround.append([label,*[n(f'{floats(r[k])[0]:.1f}',pp,key+"/"+r["class"]+"/"+k+"/point") for r in pair for k in ("AP.5","AP1","AP2","AP4")]])
    tab("surround","tab:surround","Official six-camera centre-distance average precision, percent.",
        [r" & \multicolumn{4}{c}{Cars} & \multicolumn{4}{c}{Pedestrians} \\",
         r"\cmidrule(lr){2-5}\cmidrule(lr){6-9}",
         r"Method & AP@0.5m & AP@1m & AP@2m & AP@4m & AP@0.5m & AP@1m & AP@2m & AP@4m \\"],surround,"lrrrrrrrr",spacing=0.75)
    choice_path="docs/results/s10/budget/P2_choice.json"
    choice=json.loads((data/"sources"/choice_path).read_text(encoding="utf8"))
    for field,name in [("training_images","vSevenTrainingImages"),("training_scenes","vSevenTrainingScenes"),("radius","vSevenMergeRadius")]:
        n(f'{int(choice[field]):,}' if field.startswith("training_") else str(choice[field]),choice_path,field,name)
    for row in choice["candidates"]:
        for cls in ("car","pedestrian"):
            n(f'{100*row["AP2"][cls]:.1f}',choice_path,"training OOF radius/"+str(row["radius"])+"/"+cls+"/AP2")

    # Transfer: compact rows, both classes side by side, with the original camera-plane protocol.
    rr=[]
    names={"M0":"Surface centre","M1":"Fitted source offset","M2":"Source lifting head","M3":"Target lifting head"}
    for target,heading in (("Front","CAM_FRONT_reference"),("Rear","CAM_BACK"),("Front-left","CAM_FRONT_LEFT"),("KITTI","KITTI")):
        source=next(rs for h,rs in gr if h==heading)
        for method,label in names.items():
            pair=[next((r for r in source if r["method"]==method and r["class"]==c),None) for c in ("car","pedestrian")]
            if any(r is None for r in pair):continue
            rr.append([target,label,*[m(r["R@2"],gp,heading+"/"+method+"/"+r["class"]) for r in pair]])
    kp="docs/results/s16/kitti_table.md"
    kr=tables(kp)[0][1]
    pair=[next(r for r in kr if r["method"]=="metric3d_v2" and r["row"]=="M2" and r["class"]==cls and r["range m"]=="0-inf") for cls in ("car","pedestrian")]
    rr.append(["KITTI","Metric3D v2 source head",*[m(r["R@2 % [CI]"],kp,"metric3d_v2/M2/"+r["class"]) for r in pair]])
    tab("transfer","tab:transfer",r"Oracle-mask transfer using camera x--z error; R@2 is percent. UniDepth V2 is used except where named. KITTI intervals resample raw drives; target fitting is distinct from zero-shot transfer.",
        [r"Target & Estimator & Car R@2 & Pedestrian R@2 \\"],rr,"llrr")
    # Preserve a short, auditable plot recipe beside the selected tables.
    plot["v6"]={"range_source":mp,"temporal":plot["pass_two"]["stride"],
                "precision_recall_source":"docs/results/s10/budget/M_H_threshold_precision_recall.json",
                "detector_precision_recall_source":"docs/results/s10/budget/Q_front_reference.json",
                "diagnosis_source":plot["completion"]["diagnosis_source"],"diagnosis_limits":plot["completion"]["diagnosis_limits"]}
    temporal_path="docs/results/s12/s8/vggt/README.md"
    support=re.search(r"(\d+) clips /(\d+) official-val scenes",(data/"sources"/temporal_path).read_text(encoding="utf-8"))
    n(support[1],temporal_path,"paired available-history clip count","vSixTemporalClips")
    n(support[2],temporal_path,"paired available-history scene count","vSixTemporalScenes")
    definition=re.search(r"Static speed≤([\d.]+)m/s",(data/"sources"/temporal_path).read_text(encoding="utf-8"))
    n(definition[1],temporal_path,"static at or below; moving above speed threshold","vSixStaticCut")
    (data/"v6_plot_data.json").write_text(json.dumps(plot["v6"],indent=2)+"\n",encoding="utf-8",newline="\n")
    # The corrected adaptation table is one compact two-panel float; values stay on one line.
    ft=(root/"tables/clarity_adaptation.tex").read_text(encoding="utf-8")
    ft=re.sub(r"\\caption\{.*?\}\n\\label",lambda _:r"\caption{UniDepth V2 adaptation: error at LiDAR pixels, crop-shift sensitivity and stripes (top), and oracle-mask localization (bottom). Corrected recipes remove the first collapse but show no clear car gain.}"+"\n"+r"\label",ft,flags=re.S,count=1)
    ft=ft.replace("[htbp]","[t]").replace("tab:adapt-summary","tab:adaptation")
    (dest/"adaptation.tex").write_text(ft,encoding="utf-8",newline="\n")
    disclosures=[
        ["Metric3D v2","Waymo, Cityscapes, DSEC, PandaSet; mixed indoor/outdoor","Neither declared"],
        ["UniK3D","Waymo, Argoverse 2, A2D2, DrivingStereo, aiMotive; other domains","Neither declared"],
        ["UniDepth V2","Waymo, Argoverse 2, A2D2, DrivingStereo; other domains","Neither declared"],
        ["MoGe-2","General mixture; direct metric supervision varies by corpus","Neither declared"],
        ["Depth Anything 3","Driving and general corpora; one training dataset unnamed","Incomplete disclosure"],
        ["Depth Anything V2","Virtual KITTI for metric outdoor tuning; broad pseudo-labels","Broad overlap undocumented"],
        ["Depth Pro","General mixture; both datasets listed for testing","Neither declared"],
    ]
    tab("training_data","tab:training-data","Declared training data of the general depth checkpoints. Dataset lists are disclosures, not image-level exclusion certificates; repository and checkpoint links appear in the asset inventory.",
        [r"Depth model & Declared training context & nuScenes / real KITTI \\"],disclosures,
        r">{\raggedright\arraybackslash}p{3.1cm}>{\raggedright\arraybackslash}p{7.4cm}>{\raggedright\arraybackslash}p{5.2cm}",spacing=3)
    multi_disclosures=[
        ["VGGT","Indoor, object-centric, multiview and synthetic; Mapillary, Virtual KITTI","Neither declared"],
        ["CUT3R","Broad mixture including Waymo and synthetic driving","KITTI excluded"],
        ["MASt3R","Waymo in paper and inherited DUSt3R; mixed indoor/outdoor","Neither declared"],
        ["MonST3R","Waymo and synthetic dynamic sequences; DUSt3R initialization","Neither declared"],
        ["Pi3","Synthetic urban scenes; VGGT encoder initialization","Neither declared"],
        ["VGGT-Omega","Paper includes driving data; exact reproduction mixture unspecified","Incomplete disclosure"],
        ["MapAnything","Indoor/outdoor and Mapillary street depth; released configuration","Neither declared"],
    ]
    training_cites={"VGGT":"vggt","CUT3R":"cut3r","MASt3R":"mast3r","MonST3R":"monst3r","Pi3":"pi3","VGGT-Omega":"vggt_omega","MapAnything":"mapanything",
                    "Metric3D v2":"metric3dv2","UniK3D":"unik3d","UniDepth V2":"unidepthv2","MoGe-2":"moge2","Depth Anything 3":"depthanything3","Depth Anything V2":"depthanything2","Depth Pro":"depthpro"}
    for row in multi_disclosures+disclosures:row[0]+=r"~\cite{"+training_cites[row[0]]+"}"
    tab("training_data","tab:training-data","Declared training context of all evaluated general geometry models. Lists are disclosures, not exclusion certificates; exact checkpoint links and terms are in the asset inventory.",
        [r"Depth model & Declared training context & nuScenes / real KITTI \\"],multi_disclosures+disclosures,
        r">{\raggedright\arraybackslash}p{3.1cm}>{\raggedright\arraybackslash}p{7.4cm}>{\raggedright\arraybackslash}p{5.2cm}",spacing=3)
    rr=[]
    for model,key in (("VGGT","Vggt"),("MASt3R","Mast"),("MonST3R","Monst"),("Pi3","Pi")):
        for cls,ct in (("car","Car"),("pedestrian","Ped")):
            rr.append([model,cls,r"\csname selected"+key+ct+r"Lidar\endcsname",r"\csname selected"+key+ct+r"Free\endcsname"])
    tab("scale_controls","tab:scale-controls","Training-selected scale and centre-rule controls, full validation. These fitted centre estimators differ from the class-offset rows of the main table; per-clip LiDAR-free scale preserves similar point recall.",
        [r"Model & Class & LiDAR-fitted R@2 (\%) & LiDAR-free R@2 (\%) \\"],rr,"llrr")
    lp="docs/results/s10/budget/A_lidar5.md";lr=tables(lp)[0][1]
    methods={"lidar rule":"LiDAR + geometric rule","lidar head":"LiDAR + lifting head","unidepth head":"UniDepth V2 + head"}
    rows=[[r["class"],methods[r["method"]],n(r["N restricted GT"],lp,r["class"]+"/N with at least five returns"),
           m(r["R@2 [95%]"],lp,r["class"]+"/"+r["method"]+"/R@2"),m(r["minus UniDepth points [95%]"],lp,r["class"]+"/"+r["method"]+"/paired change")]
          for r in lr]
    tab("lidar_restricted","tab:lidar-restricted","Objects with at least five LiDAR returns in the mask. Differences are paired pp against UniDepth V2, not Metric3D v2; LiDAR is clearly ahead for pedestrians, while the car-head difference includes zero.",
        [r"Class & Method & Objects & R@2 (\%) & $\Delta$ R@2 (pp) \\"],rows,"llrrr",spacing=3)
    for cls,ct in (("car","Car"),("pedestrian","Ped")):
        r=next(r for r in mt[3][1] if r["method"]=="Metric3D_primary150" and r["class"]==cls and r["range m"]=="all")
        n(f'{floats(r["R@2"])[0]:.1f}',mp,"development-excluded/Metric3D/"+cls+"/R@2 point","vSixExcluded"+ct)
    carmiss=[r for r in mt[2][1] if r["class"]=="car"]
    total=int(next(r["primary misses"] for r in carmiss if r["range"]=="all"))
    distant=sum(int(r["primary misses"]) for r in carmiss if r["range"] in ("20-30","30-40","40+"))
    n(f"{100*distant/total:.1f}",mp,"sum car misses at >=20 m divided by all car misses","vSixFarCarMissShare")
    # Preserve full URLs as clickable project links, avoiding many pages of raw URLs.
    external=(root/"sections/appendix_external.tex").read_text(encoding="utf-8")
    assets=[]
    paired_assets={}
    for line in external.splitlines():
        if " & " not in line or not line.endswith(r" \\") or line.startswith("name &"):continue
        cells=line.removesuffix(r" \\").split(" & ")
        if len(cells)!=5:continue
        name,url,revision,licence,use=cells
        model=next((model for model in ("Metric3D v2","UniK3D","Depth Pro") if name.startswith(model+" ")),None)
        if model:
            paired_assets.setdefault(model,[]).append((name,url,revision,licence,use));continue
        link=re.sub(r"\\url\{([^}]+)\}",lambda m:r"\href{"+m[1]+"}{Project / asset}",url)
        # Source code and weights keep separate rows when their terms differ.
        assets.append(" & ".join([name,revision+r"\newline "+licence,link+r"\newline "+use])+r" \\")
    for model,entries in paired_assets.items():
        code=next(r for r in entries if r[0].endswith("code"));weights=next(r for r in entries if r[0].endswith("weights"))
        code_link=re.sub(r"\\url\{([^}]+)\}",lambda m:r"\href{"+m[1]+"}{Code}",code[1])
        weight_link=re.sub(r"\\url\{([^}]+)\}",lambda m:r"\href{"+m[1]+"}{Weights}",weights[1])
        terms=weights[2]+r"\newline "+code[3]+r"; "+weights[3]
        assets.append(" & ".join([model,terms,code_link+" / "+weight_link+r"\newline Frozen metric depth"])+r" \\")
    (dest/"assets.tex").write_text("\n".join([
        r"\small\setlength{\tabcolsep}{3pt}",
        r"\begin{longtable}{@{}>{\raggedright\arraybackslash}p{3.2cm}>{\raggedright\arraybackslash}p{7.2cm}>{\raggedright\arraybackslash}p{5.5cm}@{}}",
        r"\caption{External code, models and data. Links identify the exact asset or project; code and weight licences are distinguished.}\label{tab:assets}\\\toprule",
        r"Asset & Version and terms & Link and use \\\midrule\endfirsthead",
        r"\multicolumn{3}{l}{\textit{External assets, continued}}\\\toprule Asset & Version and terms & Link and use \\\midrule\endhead",
        r"\bottomrule\endfoot",*assets,r"\end{longtable}\normalsize"
    ])+"\n",encoding="utf-8",newline="\n")
    # Defaults and search grid are read from the pinned training code, not guessed per backbone.
    hp="code/s10/training/lift_head_train.py"
    src=(data/"sources"/hp).read_text(encoding="utf-8")
    grid=re.search(r'for n in \((\d+), (\d+)\) for leaves in \((\d+), (\d+)\)',src)
    for key,value in zip(("vSixRoundsLow","vSixRoundsHigh","vSixLeavesLow","vSixLeavesHigh"),grid.groups()):
        n(value,hp,"GBT_GRID",key)
    codepath="code/s10/geometry/lift_head.py"
    src=(data/"sources"/codepath).read_text(encoding="utf-8")
    for key,argument in (("vSixLearningRate","learning_rate"),("vSixMinLeaf","min_samples_leaf"),("vSixLtwo","l2_regularization")):
        value=re.search(r"\b"+argument+r"=([\d.]+)",src)[1]
        n(value,codepath,"GBTHead/default/"+argument,key)
    confidence_path="code/s10/training/lift_head_confidence.py"
    confidence=(data/"sources"/confidence_path).read_text(encoding="utf-8")
    n(re.search(r"random_state=(\d+)",confidence)[1],confidence_path,"fit_probability/random_state","vSixHeadSeed")
    ap_path="code/s10/eval/metrics.py";ap_code=(data/"sources"/ap_path).read_text(encoding="utf-8")
    n(re.search(r"linspace\(0, 1, (\d+)\)",ap_code)[1],ap_path,"average_precision/recall grid","vSixApSamples")
    n(re.search(r"min_recall=([\d.]+)",ap_code)[1],ap_path,"average_precision/min_recall","vSixMinRecall")
    n(re.search(r"min_precision=([\d.]+)",ap_code)[1],ap_path,"average_precision/min_precision","vSixMinPrecision")
    fp="remote/runs/s14/config.json";fj=json.loads((data/"sources"/fp).read_text())
    for field,key in (("rank","vSixFtRank"),("batch_images","vSixFtBatch"),("lr_head","vSixFtHeadRate"),("lr_lora","vSixFtLoraRate"),("seed","vSixFtSeed")):
        n(fj[field],fp,field,key)


