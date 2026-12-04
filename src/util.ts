// Alat kecil bersama.

const ENT: Record<string, string> = { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" };

/** Escape teks sebelum masuk ke string HTML. */
export const esc = (s: string): string => s.replace(/[&<>"']/g, (c) => ENT[c]);

export const geraknyaDikurangi = (): boolean =>
  window.matchMedia("(prefers-reduced-motion: reduce)").matches;

/** Bungkus teks per kata agar tiap baris paling banyak `maks` karakter. */
export function bungkus(teks: string, maks: number): string[] {
  const baris: string[] = [];
  let kini = "";
  for (const kata of teks.split(/\s+/)) {
    if (!kini) kini = kata;
    else if ((kini + " " + kata).length <= maks) kini += " " + kata;
    else {
      baris.push(kini);
      kini = kata;
    }
  }
  if (kini) baris.push(kini);
  return baris;
}

export const $ = <T extends HTMLElement = HTMLElement>(id: string): T => {
  const el = document.getElementById(id);
  if (!el) throw new Error(`#${id} tidak ditemukan`);
  return el as T;
};

export const LABEL_JENIS: Record<string, string> = {
  masalah: "Masalah · buku",
  meta: "Metafisika · buku",
  epi: "Epistemologi · buku",
  sintesis: "Sintesis · buku",
  kritik: "Catatan kritis · bukan isi buku",
};
