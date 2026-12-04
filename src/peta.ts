// Tampilan 1: peta argumen dengan tur langkah demi langkah.
import type * as D3 from "d3";
import type { Data, Relasi, Simpul } from "./types.js";
import { $, bungkus, esc, geraknyaDikurangi, LABEL_JENIS } from "./util.js";

interface Node extends Simpul, D3.SimulationNodeDatum {
  x: number;
  y: number;
  w: number;
  h: number;
  teksBaris: string[];
}
interface Link extends Relasi {
  s: Node;
  t: Node;
}

const LEBAR = 184;
const ANTAR = 20;

/** Kotak bertakik 45° di kiri-atas dan kanan-bawah, berpusat di (0,0). */
const takik = (w: number, h: number, c = 10): string =>
  `M${-w / 2 + c},${-h / 2}H${w / 2}V${h / 2 - c}L${w / 2 - c},${h / 2}H${-w / 2}V${-h / 2 + c}Z`;

export function petaView(data: Data): void {
  const fig = $("peta-fig");
  const panel = $("peta-panel");
  const prev = $<HTMLButtonElement>("tur-prev");
  const next = $<HTMLButtonElement>("tur-next");
  const langkah = $("tur-langkah");
  const togKritik = $<HTMLInputElement>("tog-kritik");
  const paskanBtn = $<HTMLButtonElement>("btn-paskan");
  const gerak = !geraknyaDikurangi();

  // Simpul mulai sedikit tercerai, lalu ditarik ke tempatnya oleh simulasi gaya.
  const nodes: Node[] = data.peta.simpul.map((s, i) => {
    const teksBaris = bungkus(s.judul, 19);
    const geser = gerak ? (i % 2 ? 1 : -1) * (30 + ((i * 37) % 50)) : 0;
    return { ...s, x: s.tx + geser, y: s.ty - geser, w: LEBAR, h: 20 + teksBaris.length * ANTAR + 22, teksBaris };
  });
  const byId = new Map(nodes.map((n) => [n.id, n]));
  const links: Link[] = data.peta.relasi.map((r) => ({ ...r, s: byId.get(r.dari)!, t: byId.get(r.ke)! }));

  let tampilKritik = togKritik.checked;
  const terlihat = (n: Node): boolean => tampilKritik || n.jenis !== "kritik";
  const linkTerlihat = (l: Link): boolean => terlihat(l.s) && terlihat(l.t);

  const svg = d3.select(fig).append("svg").attr("aria-label", "Peta argumen Bab 8 sampai 9");
  const defs = svg.append("defs");
  for (const k of ["biasa", "aktif", "kritik"]) {
    defs.append("marker").attr("id", `pm-${k}`).attr("viewBox", "0 0 10 10")
      .attr("refX", 9).attr("refY", 5).attr("markerWidth", 7).attr("markerHeight", 7)
      .attr("orient", "auto-start-reverse")
      .append("path").attr("d", "M0,0L10,5L0,10z").attr("class", `mk-${k}`);
  }
  const lapis = svg.append("g");
  // Kisi layar 50 unit: lajur (250) dan baris (150) jatuh tepat di garisnya.
  defs.append("pattern").attr("id", "p-kisi").attr("width", 50).attr("height", 50).attr("patternUnits", "userSpaceOnUse")
    .append("path").attr("d", "M50 0H0V50").attr("class", "kisi-svg").attr("fill", "none");
  lapis.append("rect").attr("class", "orn").attr("x", -600).attr("y", -500).attr("width", 1700).attr("height", 3600)
    .attr("fill", "url(#p-kisi)").attr("aria-hidden", "true");
  lapis.selectAll("text.lajur").data(data.peta.lajur).join("text").attr("class", "lajur")
    .attr("x", (d) => d.x).attr("y", -66).attr("text-anchor", "middle").text((d) => d.nama);
  const gLink = lapis.append("g");
  const gLabel = lapis.append("g").attr("class", "elabel");
  const gNode = lapis.append("g");

  const linkSel = gLink.selectAll<SVGPathElement, Link>("path").data(links).join("path")
    .attr("class", (d) => (d.kritik ? "lk kritik" : "lk"))
    .attr("marker-end", (d) => `url(#pm-${d.kritik ? "kritik" : "biasa"})`);

  const nodeSel = gNode.selectAll<SVGGElement, Node>("g").data(nodes, (d) => d.id).join("g")
    .attr("class", (d) => `nd j-${d.jenis}`).attr("tabindex", 0).attr("role", "button")
    .attr("aria-label", (d) => d.judul);
  nodeSel.append("path").attr("d", (d) => takik(d.w, d.h));
  nodeSel.append("text").attr("class", "jd").attr("text-anchor", "middle")
    .selectAll("tspan")
    .data((d) => d.teksBaris.map((t, i) => ({ t, y: -d.h / 2 + 27 + i * ANTAR })))
    .join("tspan").attr("x", 0).attr("y", (d) => d.y).text((d) => d.t);
  nodeSel.append("text").attr("class", "hlm").attr("text-anchor", "middle")
    .attr("y", (d) => d.h / 2 - 11)
    .text((d) => (d.jenis === "kritik" ? "CATATAN KRITIS" : `HLM. ${d.hlm}`));

  let labelSel = gLabel.selectAll<SVGTextElement, Link>("text");

  // ── Geometri garis ──────────────────────────────────────
  function tepi(n: Node, ax: number, ay: number): [number, number] {
    const dx = ax - n.x, dy = ay - n.y;
    const s = Math.min((n.w / 2 + 4) / (Math.abs(dx) || 1e-6), (n.h / 2 + 4) / (Math.abs(dy) || 1e-6));
    return [n.x + dx * s, n.y + dy * s];
  }
  function geo(l: Link): { d: string; mx: number; my: number } {
    const { s, t } = l;
    // Simpul segaris yang berjauhan: lengkungkan ke luar agar tak menembus simpul di antaranya.
    if (Math.abs(s.x - t.x) < 40 && Math.abs(s.y - t.y) > 150) {
      const arah = s.lajur === "L" ? -1 : 1;
      const sx = s.x + (arah * s.w) / 2, ex = t.x + arah * (t.w / 2 + 3);
      const cx = s.x + arah * (s.w / 2 + 30 + 0.1 * Math.abs(t.y - s.y)), cy = (s.y + t.y) / 2;
      return { d: `M${sx},${s.y}Q${cx},${cy} ${ex},${t.y}`, mx: 0.25 * sx + 0.5 * cx + 0.25 * ex, my: cy };
    }
    const [x1, y1] = tepi(s, t.x, t.y);
    const [x2, y2] = tepi(t, s.x, s.y);
    return { d: `M${x1},${y1}L${x2},${y2}`, mx: (x1 + x2) / 2, my: (y1 + y2) / 2 };
  }
  function posisikan(): void {
    nodeSel.attr("transform", (d) => `translate(${d.x},${d.y})`);
    linkSel.attr("d", (l) => geo(l).d);
    labelSel.attr("x", (l) => geo(l).mx).attr("y", (l) => geo(l).my);
  }

  // ── Simulasi gaya: tiap simpul ditarik ke tempatnya di lajur ──
  const sim = d3.forceSimulation<Node>(nodes)
    .force("x", d3.forceX<Node>((d) => d.tx).strength(0.32))
    .force("y", d3.forceY<Node>((d) => d.ty).strength(0.32))
    .force("tabrak", d3.forceCollide<Node>((d) => d.h / 2 + 10).strength(0.7))
    .alphaDecay(0.05)
    .on("tick", posisikan);
  if (!gerak) {
    sim.stop();
    sim.tick(300);
    posisikan();
  }

  const seret = d3.drag<SVGGElement, Node>().clickDistance(5)
    .on("start", (e, d) => {
      if (gerak && !e.active) sim.alphaTarget(0.25).restart();
      d.fx = d.x;
      d.fy = d.y;
    })
    .on("drag", (e, d) => {
      d.fx = e.x;
      d.fy = e.y;
      if (!gerak) {
        d.x = e.x;
        d.y = e.y;
        posisikan();
      }
    })
    .on("end", (e, d) => {
      if (gerak && !e.active) sim.alphaTarget(0);
      d.tx = d.fx ?? d.x;
      d.ty = d.fy ?? d.y;
      d.fx = null;
      d.fy = null;
    });
  nodeSel.call(seret);

  // ── Zoom & fokus ────────────────────────────────────────
  const zoom = d3.zoom<SVGSVGElement, unknown>().scaleExtent([0.2, 2.5])
    .on("zoom", (e: D3.D3ZoomEvent<SVGSVGElement, unknown>) => lapis.attr("transform", e.transform.toString()));
  svg.call(zoom).on("dblclick.zoom", null);

  function pindah(t: D3.ZoomTransform): void {
    if (gerak) svg.transition().duration(700).ease(d3.easeCubicInOut).call(zoom.transform, t);
    else svg.call(zoom.transform, t);
  }
  function fokus(n: Node): void {
    const W = fig.clientWidth, H = fig.clientHeight;
    const k = Math.min(1.2, Math.max(0.85, W / 560));
    pindah(d3.zoomIdentity.translate(W / 2 - n.tx * k, H * 0.36 - n.ty * k).scale(k));
  }
  function paskan(): void {
    const vis = nodes.filter(terlihat);
    const x0 = d3.min(vis, (n) => n.tx - n.w / 2)! - 40, x1 = d3.max(vis, (n) => n.tx + n.w / 2)! + 40;
    const y0 = d3.min(vis, (n) => n.ty - n.h / 2)! - 100, y1 = d3.max(vis, (n) => n.ty + n.h / 2)! + 30;
    const W = fig.clientWidth, H = fig.clientHeight;
    const k = Math.min(W / (x1 - x0), H / (y1 - y0));
    pindah(d3.zoomIdentity.translate((W - k * (x0 + x1)) / 2, (H - k * (y0 + y1)) / 2).scale(k));
  }

  // ── Pilihan, panel, tur ────────────────────────────────
  let pilih = "";
  let idx = 0;
  const tur = (): string[] => data.peta.tur.filter((id) => terlihat(byId.get(id)!));

  function isiPanel(n: Node, aktif: Link[]): void {
    const item = (l: Link, lain: Node): string =>
      `<li><button type="button" data-ke="${esc(lain.id)}" class="takik j-${lain.jenis}"><span class="rl">${esc(l.label)}</span>${esc(lain.judul)}</button></li>`;
    const masuk = aktif.filter((l) => l.ke === n.id);
    const keluar = aktif.filter((l) => l.dari === n.id);
    panel.innerHTML =
      `<p class="label tag j-${n.jenis}">${esc(LABEL_JENIS[n.jenis])}</p>` +
      `<h2>${esc(n.judul)}</h2>` +
      (n.hlm ? `<p class="label hlm">hlm. ${esc(n.hlm)}</p>` : "") +
      `<p>${esc(n.ringkas)}</p>` +
      (masuk.length ? `<h3>Datang dari</h3><ul class="rel">${masuk.map((l) => item(l, l.s)).join("")}</ul>` : "") +
      (keluar.length ? `<h3>Menuju</h3><ul class="rel">${keluar.map((l) => item(l, l.t)).join("")}</ul>` : "");
  }

  function perbaruiTur(): void {
    const t = tur();
    langkah.textContent = `${idx + 1} / ${t.length}`;
    langkah.setAttribute("aria-label", `Langkah ${idx + 1} dari ${t.length}`);
    prev.disabled = idx <= 0;
    next.disabled = idx >= t.length - 1;
  }

  function tandai(id: string, fokuskan = true): void {
    pilih = id;
    const n = byId.get(id)!;
    const aktif = links.filter((l) => linkTerlihat(l) && (l.dari === id || l.ke === id));
    const dekat = new Set<string>([id]);
    for (const l of aktif) {
      dekat.add(l.dari);
      dekat.add(l.ke);
    }
    nodeSel.classed("on", (d) => d.id === id).classed("redup", (d) => !dekat.has(d.id));
    linkSel.classed("aktif", (l) => aktif.includes(l)).classed("redup", (l) => !aktif.includes(l))
      .attr("marker-end", (l) => `url(#pm-${l.kritik ? "kritik" : aktif.includes(l) ? "aktif" : "biasa"})`);
    labelSel = gLabel.selectAll<SVGTextElement, Link>("text")
      .data(aktif, (l) => `${l.dari}>${l.ke}`).join("text").attr("text-anchor", "middle").attr("dy", "0.35em")
      .text((l) => l.label);
    posisikan();
    const i = tur().indexOf(id);
    if (i >= 0) idx = i;
    perbaruiTur();
    isiPanel(n, aktif);
    if (fokuskan) fokus(n);
  }

  function terapkanKritik(): void {
    nodeSel.style("display", (d) => (terlihat(d) ? null : "none"));
    linkSel.style("display", (l) => (linkTerlihat(l) ? null : "none"));
    const kini = byId.get(pilih);
    if (!kini) return;
    const t = tur();
    if (!terlihat(kini)) tandai(t[Math.min(idx, t.length - 1)]);
    else tandai(pilih, false);
  }

  nodeSel.on("click", (_, d) => tandai(d.id));
  nodeSel.on("keydown", (e: KeyboardEvent, d) => {
    if (e.key === "Enter" || e.key === " ") {
      e.preventDefault();
      tandai(d.id);
    }
  });
  panel.addEventListener("click", (e) => {
    const b = (e.target as HTMLElement).closest<HTMLButtonElement>("button[data-ke]");
    if (b?.dataset.ke) tandai(b.dataset.ke);
  });
  prev.addEventListener("click", () => {
    const t = tur();
    if (idx > 0) tandai(t[idx - 1]);
  });
  next.addEventListener("click", () => {
    const t = tur();
    if (idx < t.length - 1) tandai(t[idx + 1]);
  });
  togKritik.addEventListener("change", () => {
    tampilKritik = togKritik.checked;
    terapkanKritik();
  });
  paskanBtn.addEventListener("click", paskan);
  document.addEventListener("keydown", (e) => {
    if ($("v-peta").hidden || (e.target as HTMLElement).closest("input, textarea, select")) return;
    if (e.key === "ArrowRight") next.click();
    if (e.key === "ArrowLeft") prev.click();
  });

  terapkanKritik();
  tandai(tur()[0]);
}
