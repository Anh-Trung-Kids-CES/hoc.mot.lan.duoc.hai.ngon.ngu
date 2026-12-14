/* =====================================================================
   CANOPY · PHÒNG ĐỔI QUÀ – lớp sau cùng (nạp sau chung/qua/qua-sau.js)
   - Sao đã kiếm = sao học Canopy + sao thầy cô thưởng + sao mang sang từ Seedling (P._carry.earn). Bảng vàng không bao giờ trừ.
   - Thú cưng, quái vật, đồ vườn, ví (đã đổi) mang sang từ Seedling ở canopy-noi.js.
   ===================================================================== */
myPoints = function () { return (P.stars || 0) + coSum() + ((P._carry && +P._carry.earn) || 0); };
GROUPS.cp = 'Canopy';
try { updStars(); } catch (e) {}
