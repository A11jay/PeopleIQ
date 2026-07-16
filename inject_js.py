import os

with open("admin-central.html", "r") as f:
    html = f.read()

# 1. Update showTab to toggle .admin-menu-item instead of .sub-tab
html = html.replace(".querySelectorAll('.sub-tab')", ".querySelectorAll('.admin-menu-item')")

# 2. Add IDs to the search inputs
html = html.replace('placeholder="Search template name..."', 'id="tmpl-search" placeholder="Search template name..."')
html = html.replace('placeholder="Customer name..."', 'id="demand-search" placeholder="Customer name..."')
html = html.replace('placeholder="Project code or customer..."', 'id="proj-search" placeholder="Project code or customer..."')

# 3. Add the JavaScript logic before </body>
js_logic = """
<script>
document.addEventListener('DOMContentLoaded', function() {
  function attachLiveSearch(inputId, panelId, colIndices) {
    const input = document.getElementById(inputId);
    if (!input) return;
    const panel = document.getElementById(panelId);
    if (!panel) return;
    const tbody = panel.querySelector('table tbody');
    if (!tbody) return;

    input.addEventListener('input', function(e) {
      const q = e.target.value.toLowerCase();
      const rows = tbody.querySelectorAll('tr');
      rows.forEach(row => {
        let text = '';
        colIndices.forEach(idx => {
           if (row.cells[idx]) text += row.cells[idx].textContent.toLowerCase() + ' ';
        });
        row.style.display = (!q || text.includes(q)) ? '' : 'none';
      });
    });
  }

  // Template Setup: search by Template Name (col 0)
  attachLiveSearch('tmpl-search', 'panel-tmpl', [0]);
  
  // Demand Management: search by Customer Name / Opp (col 2, 3)
  attachLiveSearch('demand-search', 'panel-demand', [2, 3]);
  
  // Project Master: search by Project Code / Customer (col 0, 1)
  attachLiveSearch('proj-search', 'panel-projmaster', [0, 1]);
});
</script>
"""

html = html.replace("</body>", js_logic + "\n</body>")

with open("admin-central.html", "w") as f:
    f.write(html)

print("Injected JavaScript search logic and updated showTab.")
