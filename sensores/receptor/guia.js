{
const G = window.GUIA, K = G.key;
const load = () => { try { return JSON.parse(localStorage.getItem(K)) || {}; } catch (e) { return {}; } };
const st = load();
const save = () => { try { localStorage.setItem(K, JSON.stringify(st)); } catch (e) {} };
const $ = s => document.querySelector(s);
const f1 = $('.hero .fig svg'), f2 = $('#fig2');
if (f1 && f2) f2.insertBefore(f1.cloneNode(true), f2.firstChild);
const figs = document.querySelectorAll('.fig');

$('#parts').innerHTML = G.parts.map((p, i) => `<label class="chk"><input type="checkbox" id="p${i}" data-k="p${i}"><span><span class="q">${p[0]}</span>${p[1]}<small>${p[2]}</small></span></label>`).join('');
$('#steps').innerHTML = G.steps.map((s, i) => `<li tabindex="0" data-i="${i}"><div class="hd"><h3>${s.t}</h3><input type="checkbox" id="s${i}" data-k="s${i}" aria-label="Paso hecho"></div><div class="bd">${s.h}</div></li>`).join('');
if (G.tapes) $('#tapes').innerHTML = G.tapes.map((c, i) => `<label class="tape"><span class="lb${c[2] ? ' t' : ''}">${c[0]}</span><span>${c[1]}<small>pegada</small></span><input type="checkbox" id="c${i}" data-k="c${i}"></label>`).join('');

const prog = () => {
  const n = G.steps.length, d = G.steps.filter((_, i) => st['s' + i]).length;
  $('#bar').style.width = (100 * d / n) + '%';
  $('#cnt').textContent = `${d} de ${n} pasos`;
  document.querySelectorAll('#steps>li').forEach((li, i) => li.classList.toggle('done', !!st['s' + i]));
};
document.querySelectorAll('input[data-k]').forEach(el => {
  el.checked = !!st[el.dataset.k];
  el.addEventListener('change', () => { st[el.dataset.k] = el.checked; save(); prog(); });
  el.addEventListener('click', e => e.stopPropagation());
});
const focus = i => {
  document.querySelectorAll('#steps>li').forEach(li => li.classList.toggle('cur', +li.dataset.i === i));
  const gs = i == null ? [] : G.steps[i].g || [];
  figs.forEach(f => {
    f.classList.toggle('focus', gs.length > 0);
    f.querySelectorAll('.g').forEach(g => g.classList.toggle('on', gs.includes(g.dataset.g)));
  });
  const txt = i == null ? G.cap : `Paso ${i + 1}: ${G.steps[i].t}`;
  ['#figcap', '#cap2'].forEach(s => { const c = $(s); if (c) c.textContent = txt; });
};
document.querySelectorAll('#steps>li').forEach(li => {
  const i = +li.dataset.i;
  li.addEventListener('click', () => focus(i));
  li.addEventListener('keydown', e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); focus(i); } });
});
const all = $('#allfig'); if (all) all.addEventListener('click', () => focus(null));
const cp = $('#copy');
if (cp) cp.addEventListener('click', async () => {
  try { await navigator.clipboard.writeText(G.tapes.map(c => c[0]).join('\n')); cp.textContent = 'Copiado'; }
  catch (e) { cp.textContent = 'No se pudo copiar'; }
  setTimeout(() => cp.textContent = 'Copiar textos', 1800);
});
const rs = $('#reset');
if (rs) rs.addEventListener('click', () => { Object.keys(st).forEach(k => delete st[k]); save(); document.querySelectorAll('input[data-k]').forEach(el => el.checked = false); prog(); });
prog(); focus(null);
}
