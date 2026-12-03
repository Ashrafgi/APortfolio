const filters = document.querySelectorAll('[data-filter]');
for (const button of filters) button.onclick = () => {
  filters.forEach(item => item.setAttribute('aria-pressed', String(item === button)));
  document.querySelectorAll('[data-category]').forEach(card => {
    card.hidden = button.dataset.filter !== 'All' && card.dataset.category !== button.dataset.filter;
  });
};
const dialog = document.querySelector('dialog.zoom');
if (dialog) {
  const tiles = [...document.querySelectorAll('[data-zoom]')];
  let position = 0;
  function show(index) {
    position = (index + tiles.length) % tiles.length;
    const image = tiles[position].querySelector('img');
    Object.assign(dialog.querySelector('img'), {src: image.src, alt: image.alt});
  }
  tiles.forEach((tile,index) => tile.onclick = () => {show(index);dialog.showModal()});
  dialog.querySelector('[data-prev]').onclick = () => show(position-1);
  dialog.querySelector('[data-next]').onclick = () => show(position+1);
  dialog.querySelector('[data-close]').onclick = () => dialog.close();
  dialog.onkeydown = event => {
    if (event.key === 'ArrowLeft') show(position-1);
    if (event.key === 'ArrowRight') show(position+1);
  };
}
const play = document.querySelector('.play');
if (play) document.querySelector('.controls').oninput = () => {
  play.style.background = document.querySelector('#paper').value;
  play.firstElementChild.style.transform = 'scale('+document.querySelector('#scale').value/100+') rotate('+document.querySelector('#angle').value+'deg)';
};
if (matchMedia('(hover:hover) and (prefers-reduced-motion:no-preference)').matches) {
  document.querySelectorAll('.art').forEach(art => {
    art.onpointermove = event => {const box=art.getBoundingClientRect();art.style.setProperty('--dx',((event.clientX-box.left)/box.width-.5)*9+'px');art.style.setProperty('--dy',((event.clientY-box.top)/box.height-.5)*9+'px')};
    art.onpointerleave = () => {art.style.removeProperty('--dx');art.style.removeProperty('--dy')};
  });
}
