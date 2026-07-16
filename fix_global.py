import os, glob, re

files = glob.glob("**/*.html", recursive=True)

for fpath in files:
    with open(fpath, "r", encoding="utf-8") as f:
        content = f.read()

    # 1. Colors
    content = content.replace("#2563EB", "#3B3B98")
    content = content.replace("#EFF6FF", "#EEF2FF")
    content = content.replace("#DBEAFE", "#C7D2FE")
    content = content.replace("#1E3A5F", "#1E1B4B")
    content = content.replace("#0F172A", "#1E293B")
    content = content.replace("#475569", "#64748B")
    
    # 2. Typography
    content = re.sub(r"body\s*\{\s*font-family:[^;]+;\s*font-size:\s*13px;", r"body { font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif; font-size: 14px;", content)
    
    # 3. FY 2026
    content = content.replace("FY 2026", "")
    content = content.replace("FY2026", "")
    
    # Remove empty dots/dashes left behind by removing FY 2026
    content = content.replace("·  ·", "·")
    content = content.replace("·   ·", "·")

    with open(fpath, "w", encoding="utf-8") as f:
        f.write(content)

print(f"Applied CSS tokens and removed FY 2026 from {len(files)} files.")
