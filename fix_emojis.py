import glob

files = glob.glob("**/*.html", recursive=True)
count = 0

for fpath in files:
    with open(fpath, "r", encoding="utf-8") as f:
        content = f.read()

    original = content

    content = content.replace('▶ Pipeline', 'Pipeline')
    content = content.replace('⏳ Backlog', 'Backlog')
    content = content.replace('↑ Upsell', 'Upsell')

    if content != original:
        with open(fpath, "w", encoding="utf-8") as f:
            f.write(content)
        count += 1

print(f"Removed emojis from category badges in {count} files.")
