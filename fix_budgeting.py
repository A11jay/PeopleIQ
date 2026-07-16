import re

filepath = "admin-central.html"

with open(filepath, "r", encoding="utf-8") as f:
    content = f.read()

# 1. Change the wrapper align-items from flex-start to stretch
content = content.replace(
    '<div style="display:flex;gap:14px;flex-wrap:wrap;align-items:flex-start">',
    '<div style="display:flex;gap:14px;flex-wrap:wrap;align-items:stretch">'
)

# 2. Add flex-direction:column to the 3 Option cards
content = content.replace(
    'min-width:280px">',
    'min-width:280px;display:flex;flex-direction:column;">'
)

# 3. Add margin-top:auto to the 3 Option card footers
content = content.replace(
    'justify-content:space-between;border-top:1px solid #1A56DB">',
    'justify-content:space-between;border-top:1px solid #1A56DB;margin-top:auto">'
)
content = content.replace(
    'justify-content:space-between;border-top:1px solid #276749">',
    'justify-content:space-between;border-top:1px solid #276749;margin-top:auto">'
)
content = content.replace(
    'justify-content:space-between;border-top:1px solid #D97706">',
    'justify-content:space-between;border-top:1px solid #D97706;margin-top:auto">'
)

# 4. We only want to reduce padding in Section B.
# We will split the file around Section B, modify Section B's padding, and rejoin.
parts = content.split('Section B · <span>Potential Hiring Options</span></div>')
if len(parts) == 2:
    pre = parts[0]
    rest = parts[1]
    
    subparts = rest.split('<!-- Section C:')
    if len(subparts) == 2:
        section_b = subparts[0]
        section_c = subparts[1]
        
        # Replace padding in Section B
        section_b = section_b.replace('padding:7px 12px', 'padding:7px 6px')
        section_b = section_b.replace('padding:9px 12px', 'padding:9px 6px')
        
        content = pre + 'Section B · <span>Potential Hiring Options</span></div>' + section_b + '<!-- Section C:' + section_c

with open(filepath, "w", encoding="utf-8") as f:
    f.write(content)

print("Fixed Budgeting layout.")
