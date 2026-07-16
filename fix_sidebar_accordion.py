import glob, re

files = glob.glob("**/*.html", recursive=True)

new_admin_block = """    <style>
      .sb-submenu { display: none; flex-direction: column; padding: 4px 12px 8px 32px; }
      .sb-submenu.open { display: flex; }
      .sb-sublink { font-size: 12px; color: #64748B; text-decoration: none; padding: 6px 12px; border-radius: 6px; margin-bottom: 2px; transition: all 0.15s; display: block; }
      .sb-sublink:hover { color: #1E293B; background: #F8FAFC; }
      .sb-sublink.active { color: #3B3B98; font-weight: 500; background: #EEF2FF; }
      .sb-link.has-submenu { cursor: pointer; }
    </style>
    <div class="sb-section">Admin</div>
    <div class="sb-link has-submenu" onclick="toggleSidebarMenu(this)">
      <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="3"/><path d="M19.4 15a1.65 1.65 0 0 0 .33 1.82l.06.06a2 2 0 0 1-2.83 2.83l-.06-.06a1.65 1.65 0 0 0-1.82-.33 1.65 1.65 0 0 0-1 1.51V21a2 2 0 0 1-4 0v-.09A1.65 1.65 0 0 0 9 19.4a1.65 1.65 0 0 0-1.82.33l-.06.06a2 2 0 0 1-2.83-2.83l.06-.06A1.65 1.65 0 0 0 4.68 15a1.65 1.65 0 0 0-1.51-1H3a2 2 0 0 1 0-4h.09A1.65 1.65 0 0 0 4.6 9a1.65 1.65 0 0 0-.33-1.82l-.06-.06a2 2 0 0 1 2.83-2.83l.06.06A1.65 1.65 0 0 0 9 4.68a1.65 1.65 0 0 0 1-1.51V3a2 2 0 0 1 4 0v.09a1.65 1.65 0 0 0 1 1.51 1.65 1.65 0 0 0 1.82-.33l.06-.06a2 2 0 0 1 2.83 2.83l-.06.06A1.65 1.65 0 0 0 19.4 9a1.65 1.65 0 0 0 1.51 1H21a2 2 0 0 1 0 4h-.09a1.65 1.65 0 0 0-1.51 1z"/></svg>
      Admin Central
      <svg class="sb-chevron" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="margin-left: auto; transition: transform 0.2s;"><polyline points="6 9 12 15 18 9"/></svg>
    </div>
    <div class="sb-submenu">
      <a class="sb-sublink" id="sb-tab-tmpl" href="admin-central.html?tab=tmpl">Template Setup</a>
      <a class="sb-sublink" id="sb-tab-projmaster" href="admin-central.html?tab=projmaster">Project Master</a>
      <a class="sb-sublink" id="sb-tab-orgchart" href="admin-central.html?tab=orgchart">Org Chart</a>
      <a class="sb-sublink" id="sb-tab-demand" href="admin-central.html?tab=demand">Demand Management</a>
      <a class="sb-sublink" id="sb-tab-resign" href="admin-central.html?tab=resign">Resignation Management</a>
      <a class="sb-sublink" id="sb-tab-budget" href="admin-central.html?tab=budget">Resource Budgeting</a>
      <a class="sb-sublink" id="sb-tab-bench" href="admin-central.html?tab=bench">Resource Utilisation</a>
      <a class="sb-sublink" id="sb-tab-overalloc" href="admin-central.html?tab=overalloc">Overallocation</a>
    </div>
    <script>
      function toggleSidebarMenu(el) {
         const submenu = el.nextElementSibling;
         const chevron = el.querySelector('.sb-chevron');
         if (submenu.classList.contains('open')) {
             submenu.classList.remove('open');
             if (chevron) chevron.style.transform = 'rotate(0deg)';
         } else {
             submenu.classList.add('open');
             if (chevron) chevron.style.transform = 'rotate(180deg)';
         }
      }
      
      // Auto-open if we are in admin-central
      window.addEventListener('DOMContentLoaded', () => {
         if (window.location.pathname.includes('admin-central.html')) {
             const sub = document.querySelector('.sb-submenu');
             if (sub) {
                 sub.classList.add('open');
                 const chev = document.querySelector('.sb-chevron');
                 if (chev) chev.style.transform = 'rotate(180deg)';
             }
         }
      });
    </script>"""

count = 0
for fpath in files:
    with open(fpath, "r", encoding="utf-8") as f:
        content = f.read()

    # Regex to match the Admin section header and the Admin Central link block
    pattern = r'<div class="sb-section">Admin</div>\s*<a class="sb-link"(?: active)? href="admin-central\.html">.*?Admin Central\s*</a>'
    
    if re.search(pattern, content, re.DOTALL):
        new_content = re.sub(pattern, new_admin_block, content, flags=re.DOTALL)
        with open(fpath, "w", encoding="utf-8") as f:
            f.write(new_content)
        count += 1

print(f"Updated global sidebar in {count} files.")
