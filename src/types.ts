// Bentuk data yang ditulis build.py ke dalam <script id="data">.

export type Jenis = "masalah" | "meta" | "epi" | "sintesis" | "kritik";

export interface Simpul {
  id: string;
  judul: string;
  jenis: Jenis;
  lajur: "L" | "C" | "R";
  baris: number;
  hlm: string;
  ringkas: string;
  tx: number;
  ty: number;
}

export interface Relasi {
  dari: string;
  ke: string;
  label: string;
  kritik: boolean;
}

export interface Peta {
  simpul: Simpul[];
  relasi: Relasi[];
  tur: string[];
  lajur: { nama: string; x: number }[];
}

export interface Hasil {
  ok: boolean;
  contoh: string | null;
}

export interface BarisUji {
  id: string;
  jenis: "tautologi" | "inferensi" | "dapat";
  nama: string;
  tulis: string;
  catatan: string;
  hasil: Record<string, Hasil>;
}

export interface LogikaInfo {
  id: string;
  nama: string;
  ket: string;
  nilai: { k: string; nama: string; tanda: boolean }[];
  jangkau: string[];
  valuasi2: number;
}

export interface Spektrum {
  logika: LogikaInfo[];
  baris: BarisUji[];
  verifikasi: {
    jumlah_formula: number;
    kedalaman: number;
    tautologi: Record<string, number>;
    lp_sama_klasik: boolean;
  };
  nol: { judul: string; ket: string };
  catatan: string[];
}

export interface Proposisi {
  id: string;
  teks: string;
  hlm: string;
  dunia: { id: string; ket: string }[];
  nilai: string[][];
  c: { ket: string; cc: string };
}

export interface Matriks {
  proposisi: Proposisi[];
  mode: { sekunder: string; primer: string; c: string };
  lapis: { id: string; nama: string; ket: string }[];
}

export interface HeksaSimpul {
  id: string;
  judul: string;
  jenis: "bahan" | "tesis" | "pusat";
  sudut: number | null;
  induk?: string[];
  hlm: string;
  teks: string;
}

export interface Heksa {
  simpul: HeksaSimpul[];
  konteks: { judul: string; teks: string; kritik: boolean }[];
}

export interface Data {
  peta: Peta;
  spektrum: Spektrum;
  matriks: Matriks;
  heksa: Heksa;
}
