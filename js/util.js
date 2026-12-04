// Alat kecil bersama.
const ENT = { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" };
/** Escape teks sebelum masuk ke string HTML. */
export const esc = (s) => s.replace(/[&<>"']/g, (c) => ENT[c]);
export const geraknyaDikurangi = () => window.matchMedia("(prefers-reduced-motion: reduce)").matches;
/** Bungkus teks per kata agar tiap baris paling banyak `maks` karakter. */
export function bungkus(teks, maks) {
    const baris = [];
    let kini = "";
    for (const kata of teks.split(/\s+/)) {
        if (!kini)
            kini = kata;
        else if ((kini + " " + kata).length <= maks)
            kini += " " + kata;
        else {
            baris.push(kini);
            kini = kata;
        }
    }
    if (kini)
        baris.push(kini);
    return baris;
}
export const $ = (id) => {
    const el = document.getElementById(id);
    if (!el)
        throw new Error(`#${id} tidak ditemukan`);
    return el;
};
export const LABEL_JENIS = {
    masalah: "Masalah · buku",
    meta: "Metafisika · buku",
    epi: "Epistemologi · buku",
    sintesis: "Sintesis · buku",
    kritik: "Catatan kritis · bukan isi buku",
};
