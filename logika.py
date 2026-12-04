"""Mesin logika kecil untuk spektrum Klasik, K3, LP, dan FDE.

Representasi Belnap–Dunn: setiap nilai adalah pasangan
(diberitahu-benar, diberitahu-salah).

    t = (1, 0)  benar saja
    f = (0, 1)  salah saja
    b = (1, 1)  benar sekaligus salah      (luapan / glut)
    n = (0, 0)  tidak benar, tidak salah   (celah / gap)

Nilai tertandai (designated) = komponen pertama bernilai 1.
Satu tabel operasi melayani keempat logika; yang membedakan hanya
himpunan nilai yang boleh dipakai. Dari situ relasi akses a priori
di Diagram 8.4 bisa *dihitung*, bukan sekadar digambar.
"""
from __future__ import annotations

from itertools import product

NILAI = {"t": (1, 0), "f": (0, 1), "b": (1, 1), "n": (0, 0)}
KODE = {v: k for k, v in NILAI.items()}

LOGIKA: dict[str, list[str]] = {
    "klasik": ["t", "f"],
    "k3": ["t", "n", "f"],
    "lp": ["t", "b", "f"],
    "fde": ["t", "b", "n", "f"],
}

# Formula: ("p", nama) | ("neg", A) | ("and", A, B) | ("or", A, B) | ("imp", A, B)
Formula = tuple


def at(nama: str) -> Formula:
    return ("p", nama)


def neg(a: Formula) -> Formula:
    return ("neg", a)


def dan(a: Formula, b: Formula) -> Formula:
    return ("and", a, b)


def atau(a: Formula, b: Formula) -> Formula:
    return ("or", a, b)


def maka(a: Formula, b: Formula) -> Formula:
    return ("imp", a, b)


def nilai(f: Formula, v: dict[str, tuple[int, int]]) -> tuple[int, int]:
    op = f[0]
    if op == "p":
        return v[f[1]]
    if op == "neg":
        x = nilai(f[1], v)
        return (x[1], x[0])
    a, b = nilai(f[1], v), nilai(f[2], v)
    if op == "and":
        return (a[0] & b[0], a[1] | b[1])
    if op == "or":
        return (a[0] | b[0], a[1] & b[1])
    if op == "imp":  # implikasi material: ¬A ∨ B
        return (a[1] | b[0], a[0] & b[1])
    raise ValueError(op)


def atom(f: Formula) -> set[str]:
    if f[0] == "p":
        return {f[1]}
    return set().union(*(atom(x) for x in f[1:]))


SIMBOL = {"and": "∧", "or": "∨", "imp": "→"}


def tulis(f: Formula, luar: bool = True) -> str:
    op = f[0]
    if op == "p":
        return f[1]
    if op == "neg":
        return "¬" + tulis(f[1], False)
    isi = f"{tulis(f[1], False)} {SIMBOL[op]} {tulis(f[2], False)}"
    return isi if luar else f"({isi})"


def tertandai(x: tuple[int, int]) -> bool:
    return x[0] == 1


def valuasi(atoms: list[str], logika: str):
    for kombinasi in product(LOGIKA[logika], repeat=len(atoms)):
        yield dict(zip(atoms, (NILAI[k] for k in kombinasi)))


def _fmt(v: dict[str, tuple[int, int]]) -> str:
    return ", ".join(f"{a}={KODE[x]}" for a, x in sorted(v.items()))


def sah(premis: list[Formula], kesimpulan: Formula, logika: str) -> tuple[bool, str | None]:
    """Inferensi sah: setiap valuasi yang membuat semua premis tertandai
    juga membuat kesimpulan tertandai. Bila tidak, kembalikan contoh tandingan."""
    atoms = sorted(set().union(*(atom(f) for f in [*premis, kesimpulan])))
    for v in valuasi(atoms, logika):
        if all(tertandai(nilai(p, v)) for p in premis) and not tertandai(nilai(kesimpulan, v)):
            return False, _fmt(v)
    return True, None


def dapat(f: Formula, logika: str) -> tuple[bool, str | None]:
    """Dapat dipikirkan dari logika ini: ada valuasi yang membuat f tertandai."""
    for v in valuasi(sorted(atom(f)), logika):
        if tertandai(nilai(f, v)):
            return True, _fmt(v)
    return False, None


def akses() -> dict[str, list[str]]:
    """L menjangkau M secara a priori jika semua nilai M tersedia di L:
    setiap dunia yang dibangun dengan M juga bisa dipikirkan dari L."""
    return {
        l: [m for m in LOGIKA if set(LOGIKA[m]) <= set(LOGIKA[l])]
        for l in LOGIKA
    }


def semua_formula(kedalaman: int, atoms=("P", "Q")) -> list[Formula]:
    lapis = [at(a) for a in atoms]
    semua = list(lapis)
    for _ in range(kedalaman):
        baru = [neg(a) for a in semua]
        baru += [(op, a, b) for op in ("and", "or", "imp") for a in semua for b in semua]
        semua = list(dict.fromkeys(semua + baru))
    return semua


def verifikasi(kedalaman: int = 2) -> dict:
    """Periksa klaim di sekitar Diagram 8.4 dan catatan kritis secara brute force."""
    rumus = semua_formula(kedalaman)
    taut = {l: {tulis(f) for f in rumus if sah([], f, l)[0]} for l in LOGIKA}
    hasil = {
        "jumlah_formula": len(rumus),
        "kedalaman": kedalaman,
        "tautologi": {l: len(s) for l, s in taut.items()},
        "lp_sama_klasik": taut["lp"] == taut["klasik"],
    }
    # Klaim yang harus berlaku; build gagal bila tidak.
    assert hasil["tautologi"]["k3"] == 0, "K3 seharusnya tanpa tautologi"
    assert hasil["tautologi"]["fde"] == 0, "FDE seharusnya tanpa tautologi"
    assert hasil["lp_sama_klasik"], "Tautologi LP seharusnya sama dengan Klasik"
    a = akses()
    assert a["klasik"] == ["klasik"], "Klasik seharusnya tak menjangkau logika lain"
    assert "lp" not in a["k3"], "K3 seharusnya tak menjangkau LP (hlm. 399)"
    assert set(a["fde"]) == set(LOGIKA), "FDE seharusnya menjangkau semua (hlm. 399)"
    assert "fde" not in a["lp"], "LP seharusnya tak menjangkau seluruh FDE"
    return hasil


if __name__ == "__main__":
    print(akses())
    print(verifikasi())
