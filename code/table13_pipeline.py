# Pipeline Tabel 13 (korelasi SRL dengan total actions)
# Input : workbook log LMS (sheet "6_*", header baris ke-4), survei SRL (e34e5112*).
#         Letakkan file mentah di folder data/raw/ (TIDAK disertakan di repo) dan
#         ubah GLOB_DIR di bawah bila perlu.
# Output: results/table13_total_actions.csv
# Catatan: angka yang dihasilkan skrip ini berbeda hingga 0,003 dari naskah
#          (lihat docs/verifikasi_tabel13_pseudonimisasi.md).
GLOB_DIR = "data/raw"

import glob, numpy as np, pandas as pd
from scipy.stats import spearmanr
logs=[]
for f in sorted(glob.glob(f"{GLOB_DIR}/*Timestamp_Log_Lengkap*")):
    sh=[n for n in pd.ExcelFile(f).sheet_names if n.startswith("6_")][0]
    logs.append(pd.read_excel(f, sheet_name=sh, header=3))
L=pd.concat(logs, ignore_index=True)
L["nim"]=L["NIM"].astype(str).str.strip()
L["sess"]=L["Pertemuan"].astype(str).str.extract(r"#\s*(\d+)")[0].astype(float)
keep=(L.sess<=12)&L["Jenis Aksi"].isin(["Views","Dokumen Didownload"])
ta=L[keep].groupby("nim").size().rename("total_actions").reset_index()
s=pd.read_excel(glob.glob(f"{GLOB_DIR}/e34e5112*")[0]).drop_duplicates("NIM ", keep="last")
s["nim"]=s["NIM "].astype(str).str.strip()
F=[c for c in s.columns if c.startswith("[F")]; P=[c for c in s.columns if c.startswith("[P")]
R=[c for c in s.columns if c.startswith("[R") and not c.startswith("[R5")]
num=lambda cols: s[cols].apply(pd.to_numeric, errors="coerce").mean(axis=1)
s["planning"]=num(F); s["performance"]=num(P); s["reflection"]=num(R); s["srl_total"]=num(F+P+R)
m=s.merge(ta, on="nim")
rng=np.random.default_rng(42); rows=[]
for c in ["planning","performance","reflection","srl_total"]:
    rho=spearmanr(m[c], m["total_actions"])[0]
    boot=[]
    idx=np.arange(len(m))
    for _ in range(2000):
        b=rng.choice(idx, len(idx), replace=True)
        boot.append(spearmanr(m[c].values[b], m["total_actions"].values[b])[0])
    lo,hi=np.nanpercentile(boot,[2.5,97.5])
    rows.append({"measure":c,"n":len(m),"rho":round(rho,3),"ci_low":round(lo,3),"ci_high":round(hi,3)})
out=pd.DataFrame(rows)
out.to_csv("table13_total_actions.csv", index=False)
print(out.to_string(index=False))
