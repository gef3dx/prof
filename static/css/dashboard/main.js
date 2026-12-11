// Sidebar toggle for mobile
const sidebarToggle = document.getElementById("sidebarToggle");
const sidebar = document.getElementById("sidebar");

if (sidebarToggle) {
  sidebarToggle.addEventListener("click", () => {
    sidebar.classList.toggle("open");
  });
}

document.addEventListener("click", (e) => {
  if (window.innerWidth <= 768) {
    if (!sidebar.contains(e.target) && !sidebarToggle.contains(e.target)) {
      sidebar.classList.remove("open");
    }
  }
});

// Collapsible sidebar for desktop (state saved in localStorage)
const sidebarCollapseBtn = document.getElementById("sidebarCollapse");
const COLLAPSE_KEY = "dashboard_sidebar_collapsed";

function applySidebarCollapsed(collapsed) {
  document.body.classList.toggle("sidebar-collapsed", collapsed);
  try {
    localStorage.setItem(COLLAPSE_KEY, collapsed ? "1" : "0");
  } catch (err) {}
}

if (sidebarCollapseBtn) {
  sidebarCollapseBtn.addEventListener("click", () => {
    applySidebarCollapsed(!document.body.classList.contains("sidebar-collapsed"));
  });
}

try {
  if (window.innerWidth > 768 && localStorage.getItem(COLLAPSE_KEY) === "1") {
    document.body.classList.add("sidebar-collapsed");
  }
} catch (err) {}
