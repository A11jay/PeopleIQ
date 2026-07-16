import glob

files = glob.glob("**/*.html", recursive=True)
count = 0

for fpath in files:
    with open(fpath, "r", encoding="utf-8") as f:
        content = f.read()

    original = content

    # Replace topbar text
    content = content.replace('<span class="tb-page">My Capacity Dashboard</span>', '<span class="tb-page">My Dashboard</span>')
    
    # Replace page title text
    content = content.replace('<div class="page-title">My Capacity Dashboard</div>', '<div class="page-title">My Dashboard</div>')
    
    # Replace head title
    content = content.replace('<title>RAC PeopleIQ – My Capacity Dashboard</title>', '<title>RAC PeopleIQ – My Dashboard</title>')

    if content != original:
        with open(fpath, "w", encoding="utf-8") as f:
            f.write(content)
        count += 1

print(f"Updated dashboard titles in {count} files.")
