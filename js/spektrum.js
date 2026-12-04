import { $, esc } from "./util.js";
const POS = {
    klasik: [0.5, 0.12], k3: [0.2, 0.42], lp: [0.8, 0.42], fde: [0.5, 0.7], nol: [0.5, 0.9],
};
const HASSE = [["klasik", "k3"], ["klasik", "lp"], ["k3", "fde"], ["lp", "fde"]];
const GRUP = { tautologi: "Kebenaran logis", inferensi: "Inferensi", dapat: "Dapat dipikirkan" };
export function spektrumView(data) {
    const S = data.spektrum;
    const fig = $("sp-fig");
    const panel = $("sp-panel");
    const tabel = $("sp-tabel");
    const catatan = $("sp-catatan");
    const byId = new Map(S.logika.map((l) => [l.id, l]));
    let pilih = "k3";
    const svg = d3.select(fig).append("svg").attr("aria-label", "Spektrum logika dan akses a priori");
    function gambar() {
        const W = fig.clientWidth, H = fig.clientHeight;
        if (!W || !H)
            return;
        const r = Math.max(32, Math.min(40, W * 0.07));
        const fs = r < 36 ? 14 : 16;
        const p = (id) => [POS[id][0] * W, POS[id][1] * H];
        svg.selectAll("*").remove();
        svg.append("defs").append("marker").attr("id", "sp-panah").attr("viewBox", "0 0 10 10")
            .attr("refX", 8).attr("refY", 5).attr("markerWidth", 7).attr("markerHeight", 7).attr("orient", "auto")
            .append("path").attr("d", "M0,0L10,5L0,10z").attr("class", "mk-aksen");
        svg.append("g").selectAll("line").data(HASSE).join("line").attr("class", "hasse")
            .attr("x1", (d) => p(d[0])[0]).attr("y1", (d) => p(d[0])[1])
            .attr("x2", (d) => p(d[1])[0]).attr("y2", (d) => p(d[1])[1]);
        svg.append("line").attr("class", "hasse nolg")
            .attr("x1", p("fde")[0]).attr("y1", p("fde")[1] + r + 32).attr("x2", p("nol")[0]).attr("y2", p("nol")[1]);
        // Busur akses dari logika yang sedang "ditempati".
        if (pilih !== "nol") {
            const asal = byId.get(pilih);
            const gB = svg.append("g");
            for (const l of S.logika) {
                if (l.id === pilih)
                    continue;
                const ok = asal.jangkau.includes(l.id);
                const a = p(pilih), b = p(l.id);
                const dx = b[0] - a[0], dy = b[1] - a[1], L = Math.hypot(dx, dy);
                const cx = (a[0] + b[0]) / 2 - (dy / L) * 0.2 * L, cy = (a[1] + b[1]) / 2 + (dx / L) * 0.2 * L;
                const potong = (px, py, d) => {
                    const m = Math.hypot(cx - px, cy - py);
                    return [px + ((cx - px) / m) * d, py + ((cy - py) / m) * d];
                };
                const s = potong(a[0], a[1], r + 4), e = potong(b[0], b[1], r + 7);
                gB.append("path").attr("class", ok ? "busur" : "busur buta")
                    .attr("d", `M${s[0]},${s[1]}Q${cx},${cy} ${e[0]},${e[1]}`)
                    .attr("marker-end", ok ? "url(#sp-panah)" : null);
                if (!ok) {
                    const mx = 0.25 * s[0] + 0.5 * cx + 0.25 * e[0], my = 0.25 * s[1] + 0.5 * cy + 0.25 * e[1];
                    gB.append("path").attr("class", "silang").attr("d", `M${mx - 6},${my - 6}L${mx + 6},${my + 6}M${mx + 6},${my - 6}L${mx - 6},${my + 6}`);
                }
            }
        }
        const kelas = (id) => {
            if (id === "nol")
                return `ln nol${pilih === "nol" ? " on" : ""}`;
            if (id === pilih)
                return "ln on";
            if (pilih === "nol")
                return "ln";
            return byId.get(pilih).jangkau.includes(id) ? "ln jangkau" : "ln buta";
        };
        const g = svg.append("g").selectAll("g").data([...S.logika.map((l) => l.id), "nol"]).join("g")
            .attr("class", kelas).attr("transform", (id) => `translate(${p(id)[0]},${p(id)[1]})`)
            .attr("tabindex", 0).attr("role", "button")
            .attr("aria-label", (id) => (id === "nol" ? "Spesifikasi nol" : `Berdiri di ${byId.get(id).nama}`))
            .on("click", (_, id) => setPilih(id))
            .on("keydown", (e, id) => {
            if (e.key === "Enter" || e.key === " ") {
                e.preventDefault();
                setPilih(id);
            }
        });
        g.filter((id) => id !== "nol").append("circle").attr("class", "cincin orn").attr("r", r + 7);
        g.filter((id) => id === pilih && id !== "nol").append("path").attr("class", "bidik orn")
            .attr("d", `M0,${-r - 10}V${-r - 20}M0,${r + 10}V${r + 20}M${-r - 10},0H${-r - 20}M${r + 10},0H${r + 20}`);
        g.append("circle").attr("class", "inti").attr("r", (id) => (id === "nol" ? r * 0.7 : r));
        g.append("text").attr("class", "nm").style("font-size", `${fs}px`).attr("text-anchor", "middle").attr("dy", "0.35em")
            .text((id) => (id === "nol" ? "Ø" : byId.get(id).nama));
        g.filter((id) => id !== "nol").append("text").attr("class", "nv").attr("text-anchor", "middle").attr("y", r + 38)
            .selectAll("tspan").data((id) => byId.get(id).nilai).join("tspan")
            .attr("class", (v) => (v.tanda ? "td" : null)).attr("dx", (_, i) => (i ? "0.45em" : null)).text((v) => v.k);
        g.filter((id) => id === "nol").append("text").attr("class", "nolk").attr("x", r * 0.7 + 10).attr("dy", "0.35em")
            .text("spesifikasi nol");
    }
    function isiPanel() {
        if (pilih === "nol") {
            panel.innerHTML = `<p class="label tag j-meta">Hlm. 444</p><h2>${esc(S.nol.judul)}</h2><p>${esc(S.nol.ket)}</p>`;
            return;
        }
        const l = byId.get(pilih);
        const ya = l.jangkau.filter((x) => x !== l.id).map((x) => byId.get(x).nama);
        const tidak = S.logika.filter((x) => !l.jangkau.includes(x.id)).map((x) => x.nama);
        panel.innerHTML =
            `<p class="label tag">Berdiri di logika</p><h2>${esc(l.nama)}</h2><p>${esc(l.ket)}</p>` +
                `<ul class="chips">${l.nilai.map((v) => `<li class="${v.tanda ? "td" : ""}"><b>${esc(v.k)}</b> ${esc(v.nama)}</li>`).join("")}</ul>` +
                `<p class="kecil">Berbingkai oranye = nilai tertandai, dihitung sebagai benar. ${l.valuasi2} valuasi untuk dua atom P dan Q.</p>` +
                `<dl class="akses"><dt>Terjangkau a priori</dt><dd>${ya.length ? esc(ya.join(", ")) : "hanya dirinya sendiri"}</dd>` +
                `<dt>Tak terjangkau</dt><dd>${tidak.length ? esc(tidak.join(", ")) : "tidak ada"}</dd></dl>`;
    }
    function isiTabel() {
        const kol = S.logika;
        let html = `<table><thead><tr><th scope="col">Uji</th>` +
            kol.map((l) => `<th scope="col" class="${l.id === pilih ? "on" : ""}"><button type="button" data-l="${l.id}" aria-pressed="${l.id === pilih}">${esc(l.nama)}</button></th>`).join("") +
            `</tr></thead><tbody>`;
        let grup = "";
        for (const b of S.baris) {
            if (b.jenis !== grup) {
                grup = b.jenis;
                html += `<tr class="grup"><th colspan="${kol.length + 1}" scope="rowgroup">${GRUP[grup]}</th></tr>`;
            }
            html += `<tr><th scope="row"><span class="f">${esc(b.tulis)}</span><span class="nmu">${esc(b.nama)}</span></th>` +
                kol.map((l) => {
                    const h = b.hasil[l.id];
                    const tanda = b.jenis === "dapat" ? (h.ok ? "dapat" : "tidak") : h.ok ? "✓" : "✗";
                    return `<td class="${h.ok ? "ya" : "tdk"}${l.id === pilih ? " on" : ""}">${tanda}${h.contoh ? `<span class="contoh">${esc(h.contoh)}</span>` : ""}</td>`;
                }).join("") + `</tr>`;
        }
        tabel.innerHTML = html + `</tbody></table>`;
    }
    function isiCatatan() {
        const v = S.verifikasi;
        const nama = (id) => byId.get(id).nama;
        const hitung = Object.entries(v.tautologi).map(([k, n]) => `${nama(k)} ${n}`).join(", ");
        const butir = [
            `Diperiksa brute force oleh Python: ${v.jumlah_formula} formula atas P dan Q sampai kedalaman ${v.kedalaman}. Jumlah tautologi: ${hitung}.${v.lp_sama_klasik ? " Tautologi LP persis sama dengan Klasik." : ""}`,
            ...S.baris.filter((b) => b.catatan).map((b) => `${b.nama}: ${b.catatan}`),
            ...S.catatan,
        ];
        catatan.innerHTML = butir.map((t) => `<li>${esc(t)}</li>`).join("");
    }
    function setPilih(id) {
        pilih = id;
        gambar();
        isiPanel();
        isiTabel();
    }
    tabel.addEventListener("click", (e) => {
        const b = e.target.closest("button[data-l]");
        if (b?.dataset.l)
            setPilih(b.dataset.l);
    });
    const ro = new ResizeObserver(gambar);
    ro.observe(fig);
    isiCatatan();
    setPilih(pilih);
}
