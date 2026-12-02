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
