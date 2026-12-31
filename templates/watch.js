let selected = '', active = '';
const $ = selector => document.querySelector(selector);

function showReview(stage) {
  selected = stage;
  for (const button of document.querySelectorAll('.stage'))
    button.setAttribute('aria-expanded', button.id === stage);
  for (const note of document.querySelectorAll('#review article'))
    note.hidden = note.dataset.stage !== stage;
  $('#review').hidden = !stage;
}

function follow(force = false, scroll = true) {
  const row = $('.tree .trial:has(.active)');
  const id = row?.querySelector('.trialid').textContent;
  const changed = active !== id;
  active = id;
  if (!row || !$('#follow').checked || !(changed || force)) return;
  if (force && $('#view0')) $('#view0').checked = true;
  if (!force && (selected || location.hash.startsWith('#L') || !$('.tree').offsetWidth)) return;
  for (let item = row; item; item = item.parentElement.closest('details')) item.open = true;
  if (scroll) row.querySelector('summary').scrollIntoView({block: 'nearest'});
}

document.addEventListener('click', event => {
  const button = event.target.closest('.stage');
  if (button) showReview(selected === button.id ? '' : button.id);
  if (event.target.id === 'close-review') {
    document.getElementById(selected).focus();
    showReview('');
  }
});
document.addEventListener('change', event => {
  if (event.target.id === 'follow') follow(true);
});

function replacePage(page) {
  const saved = new Map();
  const focus = document.activeElement;
  function key(el) {
    if (el.type === 'radio') {
      const label = el.parentElement.textContent;
      return el.name + ':' + (el.name === 'view' ? label.replace(/^\d+ /, '') : label);
    }
    return el.id || el.closest('details')?.dataset.key;
  }
  const focusKey = key(focus);
  for (const el of document.querySelectorAll('details, input'))
    saved.set(key(el), el.tagName === 'DETAILS' ? el.open : el.checked);
  const y = scrollY;
  document.head.querySelector('style').textContent = page.head.querySelector('style').textContent;
  page.querySelector('script').remove();
  document.body.replaceChildren(...page.body.childNodes);
  for (const el of document.querySelectorAll('details, input')) {
    if (el.tagName === 'DETAILS') el.open = saved.get(key(el)) ?? el.open;
    else if (el.type === 'checkbox' || saved.get(key(el))) el.checked = saved.get(key(el));
  }
  showReview(selected);
  if (focusKey) {
    const next = [...document.querySelectorAll('input, button')].find(el => key(el) === focusKey) ||
      document.querySelector('details[data-key="'+CSS.escape(focusKey)+'"] '+focus.tagName);
    next?.focus({preventScroll:true});
  }
  scrollTo(0, y);
  follow();
}

async function refresh() {
  const warning = $('#warning');
  try {
    const response = await fetch(location.pathname, {headers:{'If-None-Match':'"'+$('#stamp').dataset.version+'"'}});
    if (response.status === 304) warning.textContent = '';
    else if (!response.ok) warning.textContent = 'Log unavailable. Showing the last valid update.';
    else replacePage(new DOMParser().parseFromString(await response.text(), 'text/html'));
  } catch {
    warning.textContent = 'Disconnected. Showing the last valid update.';
  }
  setTimeout(refresh, 2000);
}
follow(false, false);
setTimeout(refresh, 2000);
