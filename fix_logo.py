import glob

# 1. Fix blurry logo in all files
files = glob.glob("**/*.html", recursive=True)
count = 0

for fpath in files:
    with open(fpath, "r", encoding="utf-8") as f:
        content = f.read()

    original = content

    # The original opacity is 0.55, which makes it look blurry/faded.
    # I'll change it to 1, and maybe increase the size slightly.
    content = content.replace(
        '.sb-logo-img { height: 28px; opacity: 0.55; filter: none; }',
        '.sb-logo-img { height: 32px; opacity: 1; filter: none; object-fit: contain; }'
    )
    
    # Also handle if it was already modified or slightly different spacing
    content = content.replace('opacity: 0.55;', 'opacity: 1;')

    if content != original:
        with open(fpath, "w", encoding="utf-8") as f:
            f.write(content)
        count += 1

print(f"Fixed blurry logo CSS in {count} files.")

# 2. Add it to the sign-in page login card
with open("login.html", "r", encoding="utf-8") as f:
    login_content = f.read()

# Make the logo on the left panel visible by removing the white filter
login_content = login_content.replace(
    'filter: brightness(0) invert(1);\n      opacity: 0.85;',
    'opacity: 1;'
)

# And add it inside the white login card as well so it's super obvious
card_insertion = """      <div class="login-card">
        <div style="text-align: center; margin-bottom: 24px;">
          <img src="RA_CoE_Logo.png" alt="Rolling Arrays" style="height: 40px; object-fit: contain;">
        </div>
        <h2>Sign in to PeopleIQ</h2>"""

if 'src="RA_CoE_Logo.png"' not in login_content.split('<div class="login-card">')[1]:
    login_content = login_content.replace(
        '      <div class="login-card">\n        <h2>Sign in to PeopleIQ</h2>',
        card_insertion
    )
    with open("login.html", "w", encoding="utf-8") as f:
        f.write(login_content)
    print("Added logo to login card in login.html")
