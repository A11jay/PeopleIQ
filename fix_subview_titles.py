import glob

# Only target the dashboard sub-view files
target_files = []
target_files.extend(glob.glob("**/skills.html", recursive=True))
target_files.extend(glob.glob("**/projects.html", recursive=True))

for fpath in target_files:
    with open(fpath, "r", encoding="utf-8") as f:
        content = f.read()

    # Sync topbar titles to "My Dashboard"
    content = content.replace('<span class="tb-page">My Development</span>', '<span class="tb-page">My Dashboard</span>')
    content = content.replace('<span class="tb-page">My Projects</span>', '<span class="tb-page">My Dashboard</span>')
    
    with open(fpath, "w", encoding="utf-8") as f:
        f.write(content)

print(f"Updated topbar titles in {len(target_files)} files.")
