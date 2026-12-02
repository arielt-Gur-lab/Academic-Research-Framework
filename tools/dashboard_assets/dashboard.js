"use strict";
// Progressive enhancement only; data and navigation are already in the HTML.
const feedback = document.getElementById("feedback");
let feedbackTimer;
function announce(message) {
  feedback.textContent = message;
  clearTimeout(feedbackTimer);
  feedbackTimer = setTimeout(() => { feedback.textContent = ""; }, 5000);
}
document.querySelectorAll("[data-copy]").forEach(button => {
  button.addEventListener("click", async () => {
    const target = document.getElementById(button.dataset.copy);
    try {
      if (!navigator.clipboard) throw new Error("Clipboard unavailable");
      await navigator.clipboard.writeText(target.textContent);
      announce("Invocation copied.");
    } catch {
      const selection = window.getSelection();
      const range = document.createRange();
      range.selectNodeContents(target);
      selection.removeAllRanges();
      selection.addRange(range);
      announce("Text selected. Press Ctrl+C (or ⌘C) to copy.");
    }
  });
});
const skills = [...document.querySelectorAll("[data-skill]")];
const search = document.getElementById("skill-search");
const priority = document.getElementById("priority");
const operation = document.getElementById("operation");
const agentFilter = document.getElementById("agent-filter");
function filterSkills() {
  if (!search) return;
  const terms = search.value.toLocaleLowerCase().trim().split(/[\s-]+/).filter(Boolean);
  skills.forEach(skill => {
    const haystack = skill.dataset.search.toLocaleLowerCase().replace(/-/g, " ");
    skill.hidden = !(terms.every(term => haystack.includes(term))
      && (!priority.value || priority.value === skill.dataset.priority)
      && (!operation.value || operation.value === skill.dataset.operation)
      && (!agentFilter?.value || (skill.dataset.agents || "").split(" ").includes(agentFilter.value)));
  });
  const shown = skills.filter(skill => !skill.hidden).length;
  document.getElementById("skill-count").textContent = `${shown} of ${skills.length} skills`;
  document.getElementById("no-results").hidden = shown !== 0;
}
if (search) {
  search.addEventListener("input", filterSkills);
  priority.addEventListener("change", filterSkills);
  operation.addEventListener("change", filterSkills);
  agentFilter?.addEventListener("change", filterSkills);
  document.getElementById("reset-filters").addEventListener("click", () => {
    search.value = priority.value = operation.value = "";
    if (agentFilter) agentFilter.value = "";
    filterSkills();
  });
}
document.querySelectorAll("[data-agent-filter]").forEach(button => {
  button.addEventListener("click", () => {
    search.value = priority.value = operation.value = "";
    agentFilter.value = button.dataset.agentFilter;
    filterSkills();
    agentFilter.focus();
    agentFilter.scrollIntoView({block: "center"});
  });
});
const roles = [...document.querySelectorAll('[data-role]')];
const roleSearch = document.getElementById('role-search');
const roleWorkflow = document.getElementById('role-workflow');
const roleReview = document.getElementById('role-review');
function filterRoles() {
  if (!roleSearch) return;
  const query = roleSearch.value.toLocaleLowerCase().trim();
  roles.forEach(role => {
    role.hidden = !(role.dataset.search.toLocaleLowerCase().includes(query)
      && (!roleWorkflow.value || role.dataset.workflows.split(' ').includes(roleWorkflow.value))
      && (!roleReview.value || role.dataset.review === roleReview.value));
  });
  const shown = roles.filter(role => !role.hidden).length;
  document.getElementById('role-count').textContent = `${shown} of ${roles.length} agents`;
  document.getElementById('no-roles').hidden = shown !== 0;
}
if (roleSearch) {
  roleSearch.addEventListener('input', filterRoles);
  roleWorkflow.addEventListener('change', filterRoles);
  roleReview.addEventListener('change', filterRoles);
  document.getElementById('reset-roles').addEventListener('click', () => {
    roleSearch.value = roleWorkflow.value = roleReview.value = '';
    filterRoles();
  });
}
function revealHash() {
  let anchor;
  try { anchor = decodeURIComponent(location.hash.slice(1)); } catch { return; }
  const target = document.getElementById(anchor);
  if (!target) return;
  if (target.matches('[data-role]') && target.hidden) {
    roleSearch.value = roleWorkflow.value = roleReview.value = '';
    filterRoles();
  }
  if (target.matches("[data-skill]") && target.hidden) {
    search.value = priority.value = operation.value = "";
    if (agentFilter) agentFilter.value = "";
    filterSkills();
  }
  if (target.tagName === "DETAILS") target.open = true;
  target.scrollIntoView({block: "start"});
}
window.addEventListener("hashchange", revealHash);
// Also reveal already-selected anchors when a disclosure has subsequently been closed.
document.addEventListener("click", event => {
  const link = event.target.closest('a[href^="#"]');
  if (link && link.hash === location.hash) revealHash();
});
document.querySelectorAll("[data-expand]").forEach(button => {
  button.addEventListener("click", () => {
    const details = [...document.getElementsByClassName(button.dataset.expand)];
    const open = !details.every(item => item.open);
    details.forEach(item => { item.open = open; });
    button.textContent = open ? "Collapse all stages" : "Expand all stages";
    button.setAttribute("aria-expanded", String(open));
  });
});
let printState = [];
window.addEventListener("beforeprint", () => {
  printState = [...document.querySelectorAll("details")].map(item => [item, item.open]);
  printState.forEach(([item]) => { item.open = true; });
});
window.addEventListener("afterprint", () => {
  printState.forEach(([item, open]) => { item.open = open; });
});
document.querySelectorAll("[data-print]").forEach(button => button.addEventListener("click", () => window.print()));
if (location.hash) revealHash();

const workflows = [...document.querySelectorAll('[data-workflow]')];
const workflowSearch = document.getElementById('workflow-search');
function filterWorkflows() {
  const query = workflowSearch.value.toLocaleLowerCase().trim();
  workflows.forEach(row => { row.hidden = !row.dataset.search.toLocaleLowerCase().includes(query); });
  const shown = workflows.filter(row => !row.hidden).length;
  document.getElementById('workflow-count').textContent = `${shown} of ${workflows.length} workflows`;
  document.getElementById('no-workflows').hidden = shown !== 0;
}
if (workflowSearch) {
  workflowSearch.addEventListener('input', filterWorkflows);
  document.getElementById('reset-workflows').addEventListener('click', () => {
    workflowSearch.value = ''; filterWorkflows(); workflowSearch.focus();
  });
}
