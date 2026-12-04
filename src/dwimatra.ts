// Tampilan 3: matriks semantik dwimatra (Tabel 8.3), dengan perluasan ke dunia takmungkin.
import type { Data } from "./types.js";
import { $, esc } from "./util.js";

type Mode = "primer" | "sekunder";

export function dwimatraView(data: Data): void {
  const M = data.matriks;
  const wadah = $("dm-matriks");
  const vonis = $("dm-vonis");
  const ket = $("dm-ket");
  const duniaEl = $("dm-dunia");
  const lapisEl = $("dm-lapis");
  const grupProp = $("dm-prop");
  const grupMode = $("dm-mode");
  const togC = $<HTMLInputElement>("dm-c");

  let prop = M.proposisi[0];
  let mode: Mode = "primer";
  let baris = 0;
  let pakaiC = togC.checked;

  grupProp.innerHTML = M.proposisi
    .map((p) => `<button type="button" class="takik" data-p="${esc(p.id)}">${esc(p.teks)}</button>`).join("");

  const tertandai = (v: string): boolean => v === "1" || v === "b";
  const kelas = (v: string): string => ({ "1": "v1", "0": "v0", b: "vb", "∅": "vk", "·": "vt" } as Record<string, string>)[v] ?? "";

  function sel(i: number, j: number): string {
    const n = prop.dunia.length;
    if (i < n && j < n) return prop.nilai[i][j];
    if (i < n) return "∅"; // dari dunia klasik ke C: hiperintensi sekunder kosong
    if (j < n) return "·"; // dari C ke dunia klasik: tidak dibahas buku
    return prop.c.cc;
  }

  function render(): void {
    const dunia = [...prop.dunia.map((d) => d.id), ...(pakaiC ? ["C"] : [])];
    if (baris >= dunia.length) baris = 0;
    wadah.style.setProperty("--n", String(dunia.length));
    let html = `<div class="sudut">diutarakan dari ↓<br>dievaluasi di →</div>` +
      dunia.map((d) => `<div class="kk">${d}</div>`).join("");
    dunia.forEach((di, i) => {
      html += `<button type="button" class="kb takik${mode === "sekunder" && i === baris ? " on" : ""}" data-b="${i}" aria-label="Kunci dunia aktual ${di}">${di}</button>`;
      dunia.forEach((dj, j) => {
        const v = sel(i, j);
        const on = mode === "sekunder" ? i === baris : i === j;
        html += `<div class="sel takik ${kelas(v)}${on ? " on" : ""}" role="img" aria-label="Diutarakan dari ${di}, dievaluasi di ${dj}: ${v}">${v}</div>`;
      });
    });
    wadah.innerHTML = html;

    const diag = dunia.map((_, i) => sel(i, i));
    const apriori = diag.every(tertandai);
    const deret = dunia.map((_, j) => sel(baris, j));
    const dinilai = deret.filter((v) => v !== "∅" && v !== "·");
    const niscaya = dinilai.length > 0 && dinilai.every(tertandai);
    vonis.innerHTML =
      `<p class="takik${mode === "primer" ? " aktif" : ""}"><span>Intensi primer, diagonal</span><b>${diag.join(" · ")}</b>` +
      `<em>${apriori ? "benar di semua dunia: a priori" : "ada dunia yang membuatnya salah: bukan a priori"}</em></p>` +
      `<p class="takik${mode === "sekunder" ? " aktif" : ""}"><span>Intensi sekunder, baris dari ${dunia[baris]}</span><b>${deret.join(" · ")}</b>` +
      `<em>${niscaya ? "benar di semua dunia yang dinilai: niscaya" : "tidak benar di semua dunia: kontingen"}</em></p>`;

    ket.textContent = M.mode[mode] + (pakaiC ? " " + M.mode.c : "");
    duniaEl.innerHTML = prop.dunia.map((d) => `<li><b>${esc(d.id)}</b> ${esc(d.ket)}</li>`).join("") +
      (pakaiC ? `<li><b>C</b> ${esc(prop.c.ket)}</li>` : "") +
      `<li class="kecil">b = benar sekaligus salah, tertandai di LP. ∅ = kosong. · = tidak dibahas buku. Proposisi dari hlm. ${esc(prop.hlm)}.</li>`;
    const nyala = new Set<string>(mode === "primer" ? ["i-primer", ...(pakaiC ? ["h-primer"] : [])] : ["i-sekunder", ...(pakaiC ? ["h-sekunder"] : [])]);
    lapisEl.innerHTML = M.lapis.map((l) => `<li class="${nyala.has(l.id) ? "on" : ""}"><b>${esc(l.nama)}</b> ${esc(l.ket)}</li>`).join("");

    grupProp.querySelectorAll<HTMLButtonElement>("button").forEach((b) => b.setAttribute("aria-pressed", String(b.dataset.p === prop.id)));
    grupMode.querySelectorAll<HTMLButtonElement>("button").forEach((b) => b.setAttribute("aria-pressed", String(b.dataset.m === mode)));
  }

  grupProp.addEventListener("click", (e) => {
    const b = (e.target as HTMLElement).closest<HTMLButtonElement>("button[data-p]");
    const p = M.proposisi.find((x) => x.id === b?.dataset.p);
    if (p) {
      prop = p;
      render();
    }
  });
  grupMode.addEventListener("click", (e) => {
    const b = (e.target as HTMLElement).closest<HTMLButtonElement>("button[data-m]");
    if (b?.dataset.m === "primer" || b?.dataset.m === "sekunder") {
      mode = b.dataset.m;
      render();
    }
  });
  wadah.addEventListener("click", (e) => {
    const b = (e.target as HTMLElement).closest<HTMLButtonElement>("button[data-b]");
    if (b?.dataset.b) {
      baris = Number(b.dataset.b);
      mode = "sekunder";
      render();
    }
  });
  togC.addEventListener("change", () => {
    pakaiC = togC.checked;
    render();
  });
  render();
}
