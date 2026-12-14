/* =====================================================================
   CANOPY · NỐI TÀI KHOẢN CHUNG (chị chốt 14/12/2026)
   - Cùng tên miền anh-trung-kids-ces.github.io với web Little Seed / Seedling nên dùng chung mã máy (sdl-dev),
     đăng nhập (sdl-dang-nhap): con đã đăng nhập ở Seedling thì mở Canopy là vào luôn.
   - Tiến độ Canopy tính từ 0, lưu riêng (cnp-progress trên máy; dòng "MÃ.cp" trên máy chủ lớp, cần máy chủ bản 7).
     Máy chủ còn bản cũ thì Canopy chỉ lưu trên máy này, KHÔNG gửi lên để không đè tiến độ Seedling của con.
   - Sao đã kiếm, ví, thú cưng, quái vật, đồ vườn ở Seedling mang sang một lần (P._carry, P._shop).
   - Không gửi lệnh "hello" (số ngày web) để không ghi đè số liệu Seedling trên Bảng của cô.
   ===================================================================== */
(function () {
  const sd = sget('sdl-progress', null) || {};
  let ch = false;
  if (!P.kidId && sd.kidId) { P.kidId = sd.kidId; ch = true; }
  if (!P.name && sd.name) { P.name = sd.name; ch = true; }
  if (!P._carry) {
    P._carry = { earn: Math.max(0, +sd.stars || 0), at: Date.now(), from: 'seedling' };
    if (sd._shop && (!P._shop || !Object.keys(P._shop).length)) P._shop = JSON.parse(JSON.stringify(sd._shop));
    ch = true;
  }
  if (ch) sset('cnp-progress', P);
})();

/* máy chủ: chỉ lưu Canopy khi máy chủ đã có kho riêng (bản 7) */
let CP_SV = 0;
const _cpApiRaw = apiRaw;
apiRaw = async function (q) {
  if (q && q.action === 'hello') return { ok: true, skip: true };
  if (q && (q.action === 'tai' || q.action === 'luu')) {
    if (!API_ON) return _cpApiRaw(q);
    if (!CP_SV) { const r = await _cpApiRaw({ action: 'ping' }); CP_SV = (r && +r.v) || (r && r.net ? 0 : -1); }
    if (CP_SV < 7) return { ok: false, err: CP_SV ? 'máy chủ lớp chưa bật lưu Canopy' : 'Không nối được máy chủ', net: !CP_SV };
    q = Object.assign({}, q, { kho: KHO_TD });
  }
  return _cpApiRaw(q);
};
