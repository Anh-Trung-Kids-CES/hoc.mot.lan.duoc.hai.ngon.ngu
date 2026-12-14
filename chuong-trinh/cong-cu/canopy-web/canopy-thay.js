/* =====================================================================
   CANOPY · THẦY NAM (Mr Nam · Nam老师) thay cô Hươu (chị chốt 14/12/2026)
   - Lời khen, đúng, sai, nhắc, xong: thầy nói tiếng Anh rồi tiếng Trung (SD.nam, xoay vòng câu cho đỡ lặp).
     Giọng thầy (Puck) phát file khi lô giọng đã có (SD.nam_au: id → {en, zh}); chưa có thì giọng máy của trình duyệt.
   - Tiếng Việt chỉ ở chỗ khó (≤30%): lần đầu gặp một dạng bài, dạng đề; bước Cầu nối mỗi ngày.
     Câu Việt chưa có file giọng thì chỉ hiện chữ, không dùng giọng máy (quy tắc chung của các web).
   - Bước mới "Cầu nối Anh – Trung" (type 'cn'): một cặp câu, chỗ giống – chỗ khác, lời thầy.
   ===================================================================== */
const NAM = SD.nam || {}, NAM_AU = SD.nam_au || {};
const NAM_ROT = {};
function namPick(key) { const L = NAM[key]; if (!L || !L.length) return null; NAM_ROT[key] = ((NAM_ROT[key] == null ? Math.floor(Math.random() * L.length) : NAM_ROT[key]) + 1) % L.length; return L[NAM_ROT[key]]; }
async function namSay(key) {
  const p = namPick(key); if (!p) return; const a = NAM_AU[p.id] || {}, my = RUN;
  cap('🧑‍🏫 ' + p.en + ' · ' + p.zh);
  await say({ t: p.en, l: 'en', a: a.en || '' }); if (my !== RUN) return;
  await wait(120); await say({ t: p.zh, l: 'zh', a: a.zh || '' });
}
/* lời thầy theo khoá cũ của web (ok, later, turn…): luôn Anh – Trung; khoá không có thì im lặng */
hd = function (key) { return NAM[key] ? namSay(key) : Promise.resolve(); };
/* lời ngoài bài học (Phòng quà, hành trình): chỉ hiện chữ */
hdSay = function (lines) { const L = Array.isArray(lines) ? lines : [lines]; toast(L[L.length - 1]); return Promise.resolve(); };

/* lời Việt có chèn clip {en:…}/{zh:…}: hiện chữ màu */
function viRich(s) {
  return esc(s || '').replace(/\{(en|zh):([^}]*)\}/g, (m, l, t) => `<b class="cp-ins ${l}">${l === 'zh' ? `<span class="zh">${t}</span>` : t}</b>`);
}
function viPlain(s) { return String(s || '').replace(/\{(en|zh):([^}]*)\}/g, '$2'); }

/* ---------- luật chơi: lần đầu gặp dạng bài thầy nói tiếng Việt; từ lần sau chỉ câu dẫn Anh – Trung ---------- */
rulesCard = function (body, step, run) {
  const M = Object.assign({}, T[step.type], step.lab ? { n: step.lab } : {}); let started = false; const my = RUN;
  P._tf = P._tf || {}; const first = !P._tf[step.type]; const vi = first ? ((SD.vi_type || {})[step.type] || '') : '';
  body.innerHTML = `<div class="ls-rule"><img src="${ICON(M.ic)}" alt=""><div class="ls-rtx"><span class="ls-lab">Luật chơi</span><h3>${esc(M.n)}</h3>
    ${vi ? `<div class="cp-say"><img src="tai-nguyen/cp/nhan-vat/thay_nam_mat.webp" alt=""><p>${viRich(vi)}</p></div>` : ''}
    <ol>${M.rules.map(l => `<li>${esc(l)}</li>`).join('')}</ol><div class="row ls-rrow"><button class="btn g" id="go">▶ Bắt đầu</button></div></div></div>`;
  const start = () => { if (started) return; started = true; P._tf[step.type] = 1; save(); stopAll(); run(); };
  body.querySelector('#go').onclick = () => { sfx.pop(); start(); };
  const intro = async () => { if (vi) { cap(viPlain(vi)); await wait(Math.min(3500, 600 + viPlain(vi).length * 35)); } if (my !== RUN || started) return; await hd(DAN[step.type] || 'turn'); };
  X.replay = intro; intro();
};
const DAN = { nen: 'nen', the: 'the', truyen: 'listen', cham: 'cham', noi: 'noi', pdn: 'pdn', hoi: 'hoi', goi: 'goi', game: 'game', de: 'de', tl: 'turn', lam: 'lam', chon: 'chon', cn: 'cn' };

/* ---------- tên các bước kiểu Canopy ---------- */
Object.assign(T, {
  nen: Object.assign({}, T.nen, { n: 'Ôn nhanh', sub: 'Từ con đã học', rules: ['Con chạm vào từng thẻ: nghe tiếng Anh rồi tiếng Trung.', 'Chữ Hán hiện trước, pinyin hiện sau một chút.', 'Con nói theo, chạm hết các thẻ là xong.'] }),
  cham: Object.assign({}, T.cham, { sub: 'Ai nói câu này trong truyện?' }),
  cn: { n: 'Cầu nối Anh – Trung', ic: 'ls_o_anh_trung', sub: 'Thầy Nam chỉ chỗ giống, chỗ khác', rules: ['Con nghe câu tiếng Anh, rồi câu tiếng Trung cùng nghĩa.', 'Thầy Nam chỉ cho con chỗ giống và chỗ khác của hai câu.', 'Con nói lại cả hai câu nhé.'] }
});

/* ---------- CẦU NỐI ANH – TRUNG ---------- */
R.cn = (step, body) => {
  const my = RUN; dots(0, 1);
  const note = String(step.note || '').replace(/^giống:\s*/, '');
  const [giong, khac] = note.split(/\s+·\s+khác:\s*/);
  body.innerHTML = `<div class="cp-cn">
    <div class="sx-brow en">${face('leo')}<span class="sx-bt">${esc(step.en)}</span><button class="ls-b sm" id="pe">${SVG.spk}</button></div>
    <div class="sx-brow zh">${face('xiaomei')}<span class="sx-bt"><b class="zh">${esc(step.zh)}</b><span class="sx-pyl" data-later>${esc(step.py)}</span></span><button class="ls-b sm" id="pz">${SVG.spk}</button></div>
    ${giong ? `<div class="cp-gk"><div class="cp-g"><b>Giống</b><span>${esc(giong)}</span></div>${khac ? `<div class="cp-k"><b>Khác</b><span>${esc(khac)}</span></div>` : ''}</div>` : ''}
    ${step.vi ? `<div class="cp-say"><img src="tai-nguyen/cp/nhan-vat/thay_nam_mat.webp" alt=""><p>${viRich(step.vi)}</p></div>` : ''}
    <div class="sx-microw"><div class="ls-mic idle" id="mic"><span class="ls-lv"></span>${SVG.mic}<b></b></div><span class="ls-lab" id="mt">Con nghe nhé…</span></div>
    <div class="row"><button class="btn g" id="nx" hidden>Con hiểu rồi ✓</button></div></div>`;
  revealPy(body, 1000);
  const pe = () => say(en(step.en, step.a_en)), pz = () => say(zh(step.zh, step.a_zh));
  body.querySelector('#pe').onclick = () => { stopAll(); pe(); };
  body.querySelector('#pz').onclick = () => { stopAll(); pz(); };
  body.querySelector('#nx').onclick = () => { stopAll(); sfx.ok(); star(); finish(); };
  X.replay = async () => { stopAll(); const me = RUN; await pe(); if (me !== RUN) return; await wait(300); await pz(); };
  (async () => {
    await pe(); if (my !== RUN) return; await wait(350); await pz(); if (my !== RUN) return;
    if (step.vi) { const t = viPlain(step.vi); cap(t); if (step.a_vi) await playFile(step.a_vi); else await wait(Math.min(4000, 800 + t.length * 40)); if (my !== RUN) return; }
    body.querySelector('#mt').textContent = 'Con nói câu tiếng Anh nhé!'; await hd('turn'); if (my !== RUN) return;
    let how = await micTurn(body.querySelector('#mic'), my); if (how === 'gone') return; if (how === 'rec') star();
    body.querySelector('#mt').textContent = 'Giờ con nói câu tiếng Trung nhé!'; await pz(); if (my !== RUN) return;
    how = await micTurn(body.querySelector('#mic'), my); if (how === 'gone') return; if (how === 'rec') star();
    await afterSpeak(how); if (my !== RUN) return; body.querySelector('#nx').hidden = false; body.querySelector('#mt').textContent = 'Xong rồi! Con bấm “Con hiểu rồi”.';
  })();
};

/* chữ gợi ý trên màn (không đọc thành tiếng) */
Object.assign(SD.vi, { howzh: 'Tiếng Trung nói thế nào nhỉ? Con nói thử nhé!', ans: 'Đáp án là…', start: 'Chạm để bắt đầu' });
