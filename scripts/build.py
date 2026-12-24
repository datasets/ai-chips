"""AI chips: fetch Epoch AI's machine learning hardware CSV and write data/ai-chips.csv.
python3 scripts/build.py          rebuild from archive/
python3 scripts/build.py --fetch  download first"""
import sys
from common import *
URLS={"ml_hardware.csv":"https://epoch.ai/data/ml_hardware.csv"}
if "--fetch" in sys.argv: fetch(URLS)
F=" performance (FLOP/s)"
M={"release_price_usd":"Release price (USD)","fp64_flops":"FP64 (double precision)"+F,"fp32_flops":"FP32 (single precision)"+F,"tf32_flops":"TF32 (TensorFloat-32)"+F,"fp16_flops":"FP16 (half precision)"+F,
 "tensor_fp16_flops":"Tensor-FP16/BF16"+F,"fp8_flops":"FP8"+F,"fp4_flops":"FP4"+F,"int16_ops":"INT16 performance (OP/s)","int8_ops":"INT8 performance (OP/s)","int4_ops":"INT4 performance (OP/s)","max_ops":"Max performance",
 "power_w":"TDP (W)","memory_bytes":"Memory (bytes)","memory_bandwidth_bytes_per_s":"Memory bandwidth (byte/s)","process_nm":"Process size (nm)","die_mm2":"Die Size (mm^2)","transistors_millions":"Transistors (millions)"}
src=read("ml_hardware.csv",["Hardware name","Manufacturer","Type","Release date","Foundry",*M.values()])
assert len(src)>=170 and len({r["Hardware name"] for r in src})==len(src)
rows=[{"chip":r["Hardware name"].strip(),"manufacturer":r["Manufacturer"],"type":r["Type"],"release_date":iso(r["Release date"]) if r["Release date"] else "","foundry":r["Foundry"],**{k:num(r[c]) for k,c in M.items()}} for r in src]
for r in rows:
    if r["max_ops"]=="0": r["max_ops"]=""  # Epoch writes 0 where no speed is known
rows.sort(key=lambda r:(r["release_date"] or "9999",r["chip"]))
write("ai-chips.csv",list(rows[0]),rows)
