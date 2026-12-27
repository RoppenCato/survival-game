/* The combat arena is a page of its own as far as the save goes: it is entered by loading the page anew with this mark set, and nothing done there is kept. */
const KEY = 'island3d.arena'; export const arena = (() => { try { return /[#&]arena\b/.test(location.hash) || !!sessionStorage.getItem(KEY); } catch (e) { return false; } })();
export const go = on => { try { on ? sessionStorage.setItem(KEY, '1') : sessionStorage.removeItem(KEY); } catch (e) { } if (!on && /arena/.test(location.hash)) location.hash = ''; location.reload(); };
