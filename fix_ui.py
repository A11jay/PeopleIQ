import glob, re

files = glob.glob("**/*.html", recursive=True)
count = 0

for fpath in files:
    with open(fpath, "r", encoding="utf-8") as f:
        content = f.read()

    original = content

    # 1. Remove the leftover fy-badge entirely (the red circle in screenshot)
    content = content.replace('<div class="fy-badge"></div>', '')
    content = content.replace('<div class="fy-badge">FY 2026</div>', '')
    content = content.replace('<div class="fy-badge">FY2026</div>', '')
    
    # 2. Remove the leftover sb-fy span
    content = content.replace('<span class="sb-fy"></span>', '')
    content = content.replace('<span class="sb-fy">FY 2026</span>', '')

    # 3. Center the logo by changing the justify-content on .sb-bottom-row
    # We use regex to handle any minor spacing differences
    content = re.sub(
        r'\.sb-bottom-row\s*\{\s*display:\s*flex;\s*align-items:\s*center;\s*justify-content:\s*space-between;\s*\}', 
        '.sb-bottom-row { display: flex; align-items: center; justify-content: center; }', 
        content
    )
    
    if content != original:
        with open(fpath, "w", encoding="utf-8") as f:
            f.write(content)
        count += 1

print(f"Removed badge remnants and centered logo in {count} files.")
