import { petaView } from "./peta.js";
import { spektrumView } from "./spektrum.js";
import { dwimatraView } from "./dwimatra.js";
import { mathesisView } from "./mathesis.js";
{
    const data = JSON.parse(document.getElementById("data")?.textContent ?? "{}");
    const tampilan = {
        peta: petaView,
        spektrum: spektrumView,
        dwimatra: dwimatraView,
        mathesis: mathesisView,
    };
    const siap = new Set();
    const tabs = Array.from(document.querySelectorAll("[data-tab]"));
    const tunjukkan = (nama) => {
        if (!(nama in tampilan))
            nama = "peta";
        for (const k of Object.keys(tampilan)) {
            const v = document.getElementById(`v-${k}`);
            if (v)
                v.hidden = k !== nama;
        }
        for (const t of tabs)
            t.setAttribute("aria-selected", String(t.dataset.tab === nama));
        if (siap.has(nama))
            return;
        siap.add(nama);
        requestAnimationFrame(() => {
            try {
                tampilan[nama](data);
            }
            catch (err) {
                const v = document.getElementById(`v-${nama}`);
                if (v)
                    v.insertAdjacentHTML("afterbegin", `<p class="galat">Tampilan ini gagal dimuat. Coba muat ulang halaman.</p>`);
                console.error(err);
            }
        });
    };
    for (const t of tabs) {
        t.addEventListener("click", () => {
            const nama = t.dataset.tab ?? "peta";
            tunjukkan(nama);
            try {
                if (location.hash !== `#${nama}`)
                    location.hash = nama;
            }
            catch {
                /* bingkai tertentu menolak perubahan hash; tab tetap berpindah */
            }
        });
    }
    window.addEventListener("hashchange", () => tunjukkan(location.hash.slice(1)));
    tunjukkan(location.hash.slice(1));
}
