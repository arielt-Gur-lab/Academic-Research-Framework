'use strict';
const blocks = [...document.querySelectorAll('.table-block')];
function count(block) {
  const rows = [...block.querySelectorAll('tbody tr')];
  block.querySelector('.row-count').textContent = `${rows.filter(r => !r.hidden).length} / ${rows.length} records`;
}
for (const block of blocks) {
  const input = block.querySelector('input');
  input.addEventListener('input', () => {
    const term = input.value.toLocaleLowerCase();
    for (const row of block.querySelectorAll('tbody tr')) row.hidden = !row.textContent.toLocaleLowerCase().includes(term);
    count(block);
  });
  for (const button of block.querySelectorAll('[data-sort]')) button.addEventListener('click', () => {
    const col = Number(button.dataset.sort), th = button.closest('th');
    const asc = th.getAttribute('aria-sort') !== 'ascending';
    for (const other of block.querySelectorAll('th')) other.removeAttribute('aria-sort');
    th.setAttribute('aria-sort', asc ? 'ascending' : 'descending');
    const body = block.querySelector('tbody');
    const rows = [...body.rows];
    rows.sort((a,b) => {
      const x = a.cells[col].textContent, y = b.cells[col].textContent;
      const numeric = /^[-+]?(?:\d+\.?\d*|\.\d+)(?:e[-+]?\d+)?$/i;
      const order = numeric.test(x) && numeric.test(y) ? Number(x)-Number(y) : x.localeCompare(y, undefined, {numeric:true});
      return (asc ? 1 : -1) * order;
    });
    body.append(...rows);
  });
  count(block);
}
document.querySelector('#reset').addEventListener('click', () => {
  for (const block of blocks) { const input = block.querySelector('input'); input.value = ''; input.dispatchEvent(new Event('input')); }
});
let openBeforePrint;
window.addEventListener('beforeprint', () => {
  openBeforePrint = [...document.querySelectorAll('details')].map(el => [el,el.open]);
  for (const [el] of openBeforePrint) el.open = true;
  for (const table of document.querySelectorAll('table')) {
    table.style.removeProperty('--print-scale');
    // A4 with 14 mm margins: scale wide tables together; never split an identifier.
    const available = Math.min(table.parentElement.clientWidth, 182 * 96 / 25.4);
    const width = Math.max(table.getBoundingClientRect().width, table.scrollWidth);
    table.style.setProperty('--print-scale', Math.min(1, available / width));
  }
});
window.addEventListener('afterprint', () => {
  for (const [el,open] of openBeforePrint || []) el.open = open;
  for (const table of document.querySelectorAll('table')) table.style.removeProperty('--print-scale');
});
document.querySelector('#print').addEventListener('click', () => window.print());
document.querySelector('#download').addEventListener('click', () => {
  const blob = new Blob([document.querySelector('#report-data').textContent], {type:'application/json'});
  const url = URL.createObjectURL(blob), a = document.createElement('a');
  a.href = url; a.download = 'scientific-report.json'; a.click(); setTimeout(() => URL.revokeObjectURL(url), 1000);
});


// Shared component interactions; source records are never modified.
function saveLocal(data, type, filename) {
  const url = URL.createObjectURL(new Blob([data], {type}));
  const a = document.createElement('a');
  a.href = url; a.download = filename; a.click();
  setTimeout(() => URL.revokeObjectURL(url), 1000);
}
function csvField(value) {
  let s = value === null ? '' : typeof value === 'object' ? JSON.stringify(value) : String(value);
  // Spreadsheet-formula defense applies to text only. JSON retains the exact original.
  if (typeof value === 'string' && (/^\s*[=+\-@]/.test(s) || /^[\t\r\n]/.test(s))) s = "'" + s;
  return '"' + s.replace(/"/g, '""') + '"';
}
for (const block of blocks) {
  const search = block.querySelector('input[type=search]');
  const filters = block.querySelector('.column-filters');
  const raw = JSON.parse(block.dataset.export);
  const detail = document.createElement('details');
  const summary = document.createElement('summary');
  summary.textContent = 'Filter individual columns';
  detail.append(summary);
  const inputs = raw.columns.map((column, i) => {
    const label = document.createElement('label');
    label.textContent = column.replaceAll('_',' ') + ' ';
    const input = document.createElement('input');
    input.type = 'search'; input.placeholder = 'Contains…';
    input.addEventListener('input', apply);
    label.append(input); detail.append(label);
    return input;
  });
  filters.append(detail);
  function apply() {
    const term = search.value.toLocaleLowerCase();
    const terms = inputs.map(el => el.value.toLocaleLowerCase());
    for (const row of block.querySelectorAll('tbody tr')) {
      row.hidden = !row.textContent.toLocaleLowerCase().includes(term) ||
        terms.some((t, i) => t && !row.cells[i].textContent.toLocaleLowerCase().includes(t));
    }
    count(block);
  }
  search.addEventListener('input', apply);
  document.querySelector('#reset').addEventListener('click', () => {
    inputs.forEach(input => input.value = ''); apply();
  });
  block.querySelector('[data-csv-export]').addEventListener('click', () => {
    const csv = [raw.columns, ...raw.rows].map(row => row.map(csvField).join(',')).join('\r\n') + '\r\n';
    saveLocal(csv, 'text/csv;charset=utf-8', 'scientific-records.csv');
  });
}
const linked = [...document.querySelectorAll('[data-selection-group]')];
const selectionStatus = document.createElement('p');
selectionStatus.setAttribute('aria-live','polite');
selectionStatus.className = 'selection-status';
if (linked.length) document.querySelector('.actions').after(selectionStatus);
function clearSelection() {
  for (const c of linked) for (const mark of c.querySelectorAll('[data-record-id]')) mark.classList.remove('selected');
  selectionStatus.textContent = '';
}
for (const component of linked) {
  for (const mark of component.querySelectorAll('[data-record-id]')) mark.tabIndex = 0;
  function select(event) {
    const mark = event.target.closest('[data-record-id]');
    if (!mark || !component.contains(mark)) return;
    if (event.type === 'keydown' && event.key !== 'Enter' && event.key !== ' ') return;
    if (event.target.closest('a,button,input')) return;
    if (event.type === 'keydown') event.preventDefault();
    const id = mark.dataset.recordId, group = component.dataset.selectionGroup;
    clearSelection();
    let count = 0;
    for (const other of linked) {
      if (other.dataset.selectionGroup !== group) continue;
      for (const node of other.querySelectorAll('[data-record-id]')) {
        if (node.dataset.recordId === id) { node.classList.add('selected'); count++; }
      }
    }
    selectionStatus.textContent = 'Selected ' + id + ' · ' + count + ' matching marks in ' + group + ' (filters unchanged)';
  }
  component.addEventListener('click', select);
  component.addEventListener('keydown', select);
}
document.querySelector('#reset').addEventListener('click', clearSelection);
for (const figure of document.querySelectorAll('.component-figure')) {
  const svg = figure.querySelector('svg'), zoom = figure.querySelector('[data-zoom]');
  function setZoom() { svg.style.width = zoom.value + '%'; }
  zoom.addEventListener('input', setZoom);
  figure.querySelector('[data-zoom-reset]').addEventListener('click', () => { zoom.value = '100'; setZoom(); });
  document.querySelector('#reset').addEventListener('click', () => { zoom.value = '100'; setZoom(); });
  figure.querySelector('[data-svg-export]').addEventListener('click', () => {
    const clone = svg.cloneNode(true);
    clone.style.removeProperty('width');
    clone.querySelectorAll('.selected').forEach(node => node.classList.remove('selected'));
    saveLocal(new XMLSerializer().serializeToString(clone), 'image/svg+xml', 'scientific-figure.svg');
  });
}
