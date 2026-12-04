import { $, bungkus, esc } from "./util.js";
const rad = (a) => (a * Math.PI) / 180;
const takik = (w, h, c = 9) => `M${-w / 2 + c},${-h / 2}H${w / 2}V${h / 2 - c}L${w / 2 - c},${h / 2}H${-w / 2}V${-h / 2 + c}Z`;
export function mathesisView(data) {
    const H = data.heksa;
    const fig = $("mx-fig");
    const panel = $("mx-panel");
    const byId = new Map(H.simpul.map((s) => [s.id, s]));
    const tepi = H.simpul.filter((s) => s.jenis !== "pusat");
    const tesis = H.simpul.filter((s) => s.jenis === "tesis");
    let pilih = "pusat";
    const svg = d3.select(fig).append("svg").attr("aria-label", "Skema konseptual mathesis universalis");
    function terkait(id) {
        const s = byId.get(id);
        if (s.jenis === "pusat")
            return new Set(H.simpul.map((x) => x.id));
        if (s.jenis === "tesis")
            return new Set([id, ...(s.induk ?? [])]);
        return new Set([id, ...tesis.filter((t) => t.induk?.includes(id)).map((t) => t.id)]);
    }
    function gambar() {
        const W = fig.clientWidth, Ht = fig.clientHeight;
        if (!W || !Ht)
            return;
        svg.selectAll("*").remove();
        const cx = W / 2, cy = Ht / 2;
        const r0 = Math.min(W * 0.28, Ht * 0.26);
        const bw = Math.min(176, W * 0.38);
        const maks = Math.max(12, Math.floor((bw - 16) / 8.2));
        const baris = new Map(tepi.map((s) => [s.id, bungkus(s.judul, maks)]));
        const bh = 34 + Math.max(...[...baris.values()].map((b) => b.length)) * 18;
        const rx = W / 2 - bw / 2 - 10, ry = Ht / 2 - bh / 2 - 10;
        const titik = (s) => [cx + r0 * Math.cos(rad(s.sudut)), cy + r0 * Math.sin(rad(s.sudut))];
        const kotak = (s) => [cx + rx * Math.cos(rad(s.sudut)), cy + ry * Math.sin(rad(s.sudut))];
        const rel = terkait(pilih);
        // Geometri sakral: lingkar luar putus, lingkar utama, heksagram, lingkar dalam heksagon.
        const g0 = svg.append("g");
        g0.append("circle").attr("class", "hx-ling putus orn").attr("cx", cx).attr("cy", cy).attr("r", r0 * 1.18);
        g0.append("circle").attr("class", "hx-ling").attr("cx", cx).attr("cy", cy).attr("r", r0);
        g0.append("circle").attr("class", "hx-ling orn").attr("cx", cx).attr("cy", cy).attr("r", r0 / 2);
        for (const s of tepi) {
            const [x1, y1] = titik(s), [x2, y2] = kotak(s);
            g0.append("line").attr("class", "hx-tuntun").attr("x1", x1).attr("y1", y1).attr("x2", x2).attr("y2", y2);
        }
        for (const jenis of ["bahan", "tesis"]) {
            g0.append("polygon").attr("class", `hx-tri ${jenis}`)
                .attr("points", H.simpul.filter((s) => s.jenis === jenis).map((s) => titik(s).join(",")).join(" "));
        }
        // Busur menyala: dari induk ke tesis turunannya, di sepanjang lingkar utama.
        if (pilih !== "pusat") {
            for (const t of tesis) {
                if (!rel.has(t.id))
                    continue;
                for (const iid of t.induk ?? []) {
                    if (!rel.has(iid))
                        continue;
                    const a = byId.get(iid), [x1, y1] = titik(a), [x2, y2] = titik(t);
                    const d = ((t.sudut - a.sudut + 540) % 360) - 180;
                    g0.append("path").attr("class", "busur-on")
                        .attr("d", `M${x1},${y1}A${r0},${r0} 0 0 ${d > 0 ? 1 : 0} ${x2},${y2}`);
                }
            }
        }
        for (const s of tepi) {
            const [x, y] = titik(s);
            g0.append("circle").attr("class", `hx-titik${rel.has(s.id) && pilih !== "pusat" ? " on" : ""}`).attr("cx", x).attr("cy", y).attr("r", 4);
        }
        // Kotak label.
        const gK = svg.append("g").selectAll("g").data(tepi).join("g")
            .attr("class", (s) => `hb ${s.jenis}${s.id === pilih ? " on" : ""}${rel.has(s.id) ? "" : " redup"}`)
            .attr("transform", (s) => `translate(${kotak(s)[0]},${kotak(s)[1]})`)
            .attr("tabindex", 0).attr("role", "button").attr("aria-label", (s) => s.judul);
        gK.append("path").attr("d", takik(bw, bh));
        gK.append("text").attr("class", "rom-t").attr("text-anchor", "middle").attr("y", -bh / 2 + 19)
            .text((s) => (s.jenis === "tesis" ? s.id.toUpperCase() : "BAHAN"));
        gK.append("text").attr("text-anchor", "middle").selectAll("tspan")
            .data((s) => baris.get(s.id).map((t, i) => ({ t, y: -bh / 2 + 40 + i * 18 })))
            .join("tspan").attr("x", 0).attr("y", (d) => d.y).text((d) => d.t);
        // Pusat: mathesis universalis di dalam heksagon dalam.
        const fs = Math.max(12, Math.min(22, r0 * 0.13));
        const pusat = svg.append("g").datum(byId.get("pusat"))
            .attr("class", `pusat${pilih === "pusat" ? " on" : ""}`).attr("transform", `translate(${cx},${cy})`)
            .attr("tabindex", 0).attr("role", "button").attr("aria-label", "Mathesis universalis");
        pusat.append("circle").attr("r", r0 * 0.5);
        pusat.append("text").attr("text-anchor", "middle").style("font-size", `${fs}px`)
            .selectAll("tspan").data(["MATHESIS", "UNIVERSALIS"]).join("tspan")
            .attr("x", 0).attr("y", (_, i) => (i - 0.5) * fs * 1.25).attr("dy", "0.35em").text((d) => d);
        svg.selectAll("g.hb, g.pusat")
            .on("click", (_, s) => setPilih(s.id))
            .on("keydown", (e, s) => {
            if (e.key === "Enter" || e.key === " ") {
                e.preventDefault();
                setPilih(s.id);
            }
        });
    }
    function isiPanel() {
        const s = byId.get(pilih);
        const tag = s.jenis === "pusat" ? "Pusat skema" : s.jenis === "tesis" ? `Tesis turunan ${s.id.toUpperCase()}` : "Bahan";
        let html = `<p class="label tag">${tag} · hlm. ${esc(s.hlm)}</p><h2>${esc(s.judul)}</h2><p>${esc(s.teks)}</p>`;
        if (s.jenis === "tesis") {
            html += `<h3>Lahir dari</h3><ul class="rel">${(s.induk ?? []).map((i) => `<li><button type="button" class="takik" data-h="${i}">${esc(byId.get(i).judul)}</button></li>`).join("")}</ul>`;
        }
        else if (s.jenis === "bahan") {
            const anak = tesis.filter((t) => t.induk?.includes(s.id));
            html += `<h3>Ikut melahirkan</h3><ul class="rel">${anak.map((t) => `<li><button type="button" class="takik" data-h="${t.id}">${esc(t.judul)}</button></li>`).join("")}</ul>`;
        }
        else {
            html += H.konteks.map((k) => `<div class="glos${k.kritik ? " kritik" : ""}"><h3>${esc(k.judul)}</h3><p>${esc(k.teks)}</p></div>`).join("");
        }
        panel.innerHTML = html;
    }
    function setPilih(id) {
        pilih = id;
        gambar();
        isiPanel();
    }
    panel.addEventListener("click", (e) => {
        const b = e.target.closest("button[data-h]");
        if (b?.dataset.h)
            setPilih(b.dataset.h);
    });
    const ro = new ResizeObserver(gambar);
    ro.observe(fig);
    setPilih(pilih);
}
