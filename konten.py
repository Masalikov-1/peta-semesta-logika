"""Konten peta argumen Bab 8–9.

Setiap simpul: (id, judul, jenis, lajur, baris, halaman, ringkasan).
jenis: masalah | meta | epi | sintesis | kritik
lajur: L (metafisika) | C (tengah) | R (epistemologi)
Simpul berjenis "kritik" adalah catatan kita, bukan isi buku.
"""

SIMPUL = [
    # ── Masalah ───────────────────────────────────────────────
    ("krisis", "Krisis fondasional logika", "masalah", "C", 0, "353–355",
     "Sistem logika yang sah ada banyak: klasik, parakonsisten, intuisionistik, dan seterusnya. "
     "Karena itu, pertanyaan pokok filsafat logika harus dijawab untuk sembarang sistem dalam "
     "spektrum logika tertata, bukan satu atau dua sistem saja. Bab 8 menggarap sisi materialnya: "
     "metafisika dan epistemologi."),
    ("holisme", "Logika diadili sebagai perhimpunan", "masalah", "C", 1, "354–355",
     "Penulis meminjam ungkapan Quine (1963b, 41), corporate body. Dalam Two Dogmas, Quine berpendapat "
     "bahwa pernyataan kita diuji pengalaman sebagai satu kesatuan. Di sini yang diadili secara filosofis "
     "adalah totalitas sistem logika, bukan sistem satu per satu."),
    ("tantangan-meta", "Tantangan metafisika logika", "meta", "L", 1, "354",
     "Bagaimana hubungan kenyataan logis dengan kenyataan fisik, sedemikian rupa sehingga jawabannya "
     "berlaku untuk sembarang sistem dalam spektrum logika tertata?"),
    ("tantangan-epi", "Tantangan epistemologi logika", "epi", "R", 1, "354",
     "Bagaimana hubungan pengetahuan manusia dengan kenyataan logis, sedemikian rupa sehingga jawabannya "
     "berlaku untuk sembarang sistem dalam spektrum logika tertata?"),

    # ── Metafisika lama (Tabel 8.1) ───────────────────────────
    ("frege", "Realisme ante rem (Frege)", "meta", "L", 2, "355, 371",
     "Kenyataan logis berdiri sendiri di alam ketiga, di luar ranah subjektif dan empiris. Masalahnya: "
     "ontologinya boros (jenggot Plato) karena harus mempostulatkan tak terhingga objek logis, dan hanya "
     "bekerja untuk logika klasik."),
    ("resnik", "Antirealisme (Resnik)", "meta", "L", 3, "355, 371",
     "Logika hanyalah aturan berpikir yang bertumpu pada konvensi atau struktur psikologis. Ontologinya "
     "sangat hemat (lanskap gurun), tetapi kebenaran logis direduksi secara sosiologis atau psikologis, "
     "dan keteraturan logis dunia jadi tampak seperti mukjizat."),
    ("sher-in-re", "Realisme in re (Sher)", "meta", "L", 4, "355, 371",
     "Kenyataan logis adalah aspek semesta fisik yang tetap dalam setiap permutasi sifat-sifatnya: kriteria "
     "invariansi Tarski–Sher, perluasan Program Erlangen ke logika. Masalahnya: reduksi fisikalistik, batas "
     "permutasinya dipatok pada logika klasik, dan sistem non-klasik serta sistem yang tak terwujud di "
     "semesta fisik tak terjelaskan."),
    ("masalah-meta", "Dua kekeliruan metafisika", "meta", "L", 5, "371",
     "Semua tawaran lama jatuh ke salah satu dari dua kekeliruan: membatasi ontologi pada satu varian "
     "logika (dunia dalam batas logika klasik), atau membatasi logika pada satu varian ontologi (logika "
     "dalam batas dunia yang diberikan secara empiris). Akibatnya pendasaran metafisisnya hanya parsial."),

    # ── Epistemologi lama (Tabel 8.2) ─────────────────────────
    ("rasionalisme-ekstrem", "Rasionalisme ekstrem (Leibniz, Frege)", "epi", "R", 2, "378, 384",
     "Pengetahuan logis bersifat analitik a priori dan berakar pada ide bawaan, seperti terang kodrati "
     "nalar Descartes. Masalahnya: kriteria intuitif kebenaran logis masih terbatas pada logika klasik, "
     "dan tak bisa menjelaskan gejala empiris yang bertentangan dengan asas klasik, misalnya gejala kuantum."),
    ("naturalisme-ekstrem", "Naturalisme ekstrem (Quine)", "epi", "R", 3, "384",
     "Pengetahuan logis sintetik a posteriori: konvensional di pusat dan bisa direvisi bila penerapannya "
     "bertentangan dengan temuan empiris di pinggiran. Masalahnya: pembedaan pusat–pinggiran mengembalikan "
     "pembedaan analitik–sintetik, dan tak bisa menjelaskan akses ke situasi kontrafaktual."),
    ("naturalisme-moderat", "Naturalisme moderat (Sher)", "epi", "R", 4, "384",
     "Pengetahuan logis berakar pada struktur a priori pikiran, tetapi bisa difalsifikasi oleh temuan "
     "empiris yang menunjukkan ketidakberlakuannya. Masalahnya: pengetahuan logis jadi bisa digantikan "
     "pengetahuan empiris, dan akses ke situasi antifaktual (yang melanggar hukum logika klasik) tak terjelaskan."),
    ("masalah-epi", "Dua kekeliruan epistemologi", "epi", "R", 5, "384–387",
     "Membatasi pengetahuan pada satu varian logika (pengetahuan empiris dalam batas logika klasik), atau "
     "membatasi logika pada satu varian pengetahuan (logika dalam batas pengetahuan empiris). Yang "
     "dibutuhkan: rasionalisme yang diperluas hingga menjangkau sistem paling eksotis dalam spektrum."),

    # ── Tawaran metafisika ────────────────────────────────────
    ("struktur", "Struktur universal ⟨S,R,K,N,T⟩", "meta", "L", 6, "376, 444",
     "Satu-satunya objek primitif. S = semesta dunia-mungkin, R = relasi akses, K = himpunan nilai-kebenaran, "
     "N = nilai yang ditandai, T = fungsi penafsiran. Bentuknya sama dengan model umum logika modal "
     "bernilai-banyak: bingkai Kripke digabung matriks logis. Setiap cara mengisinya menghasilkan satu sistem logika."),
    ("lewis", "Realisme modal (Lewis)", "meta", "L", 7, "444–446",
     "Dunia-mungkin sungguh ada. Di Bab IX, realisme modal Lewis disebut sebagai salah satu bahan realisme "
     "hiperintensional (T1). Bagi Lewis dunia adalah jumlah maksimal objek yang saling terkait secara "
     "spasio-temporal, sehingga dunia tanpa objek tak mungkin ada (Melia 2003)."),
    ("isomorfisme", "Rantai isomorfisme: logika = struktur dunia", "meta", "L", 8, "376–377",
     "Penafsiran atas struktur ≅ L (semua sistem logika) ≅ K (semua kombinasinya) ≅ P (semua proposisi, nama "
     "objek diganti nilai-kebenaran) ≅ D (semua dunia, mungkin maupun takmungkin). Rantainya menutup jadi "
     "lingkaran (Diagram 8.1). Kesimpulannya: struktur logis adalah struktur ontologis; logika adalah "
     "struktur sembarang dunia."),
    ("realisme-hiper", "Realisme hiperintensional", "meta", "L", 9, "375–378",
     "Realisme ante rem dengan ontologi kecil. Primitifnya hanya struktur universal; semua dunia beserta "
     "entitasnya adalah permutasi penafsiran atas struktur itu. Contoh: spesifikasikan struktur sebagai LP, "
     "kumpulkan semua variasi input nilai, maka diperoleh semua dunia-mungkin menurut LP. Gabungan seluruhnya "
     "memuat entitas aktual, kontrafaktual, dan antifaktual."),
    ("spesifikasi-nol", "Spesifikasi nol: ketiadaan struktur", "meta", "L", 10, "444",
     "Analog himpunan Russell: adakah dunia yang tak bisa diturunkan dari struktur? Jawab penulis: isi semua "
     "komponen dengan nol (nol dunia, nol relata, nol nilai, nol fungsi penafsiran). Ketiadaan struktur pun "
     "sebuah spesifikasi. Dengan begitu dunia kosong, yang mustahil dalam realisme modal Lewis, dimungkinkan."),

    # ── Jembatan Chalmers ─────────────────────────────────────
    ("keterpikiran", "Tesis keterpikiran", "epi", "R", 6, "387–389",
     "Jika sesuatu bisa dipikirkan, maka ia mungkin. Silsilahnya: argumen ontologis Anselmus, cogito Descartes "
     "yang dibaca sebagai argumen modal, gunung emas Hume, hingga argumen zombie Chalmers (1996). Modalitas "
     "epistemik dijadikan patokan bagi modalitas metafisis."),
    ("segitiga", "Segitiga emas: Frege, Carnap, Kant", "epi", "R", 7, "389–392",
     "Tiga jembatan (Diagram 8.3). Frege: nalar–makna (sama makna jika A↔B tak signifikan secara kognitif). "
     "Carnap: makna–keniscayaan (sama intensi jika A↔B niscaya). Kant: keniscayaan–a priori. Dari situ Chalmers "
     "menurunkan Tesis Neo-Fregean dan hubungan a priori ↔ modalitas."),
    ("kripke", "Kripke: niscaya tapi a posteriori", "epi", "R", 8, "392–393",
     "Nama diri dan istilah jenis alamiah adalah penunjuk tegar. 'Air adalah H₂O' niscaya, tetapi hanya "
     "diketahui lewat pengalaman. Tesis Kant runtuh, Tesis Neo-Fregean ikut runtuh, dan segitiga emas patah."),
    ("dwimatra", "Semantik dwimatra (Chalmers)", "epi", "R", 9, "393–396",
     "Ada dua intensi. Intensi sekunder: dunia lain dinilai dari dunia aktual yang dikunci (baris matriks); "
     "inilah keniscayaan Kripke. Intensi primer: setiap dunia dianggap sebagai yang aktual (diagonal matriks). "
     "Proposisi a priori = diagonalnya niscaya benar. Segitiga emas pulih, dan keterpikiran a priori kembali "
     "menjamin kemungkinan. Coba di tab Dwimatra."),

    # ── Tawaran epistemologi ──────────────────────────────────
    ("hiperintensi", "Hiperintensi: dunia takmungkin sebagai aktual", "epi", "R", 10, "396–398",
     "Celah Chalmers: keterpikirannya dipatok pada syarat bebas-kontradiksi, jadi 'persegi bulat' tak "
     "terpikirkan. Penulis memperluas intensi primer menjadi fungsi dari dunia-takmungkin-sebagai-dunia-aktual. "
     "Hasilnya lima lapis: ekstensi, intensi sekunder dan primer, hiperintensi sekunder (selalu kosong) dan "
     "primer (selalu berisi)."),
    ("relativitas-akses", "Akses a priori itu relatif", "epi", "R", 11, "398–400",
     "Apa yang bisa dipikirkan bergantung pada logika tempat penalar berdiri (Diagram 8.4). Dari Klasik, celah "
     "nilai (K3) dan kontradiksi benar (LP) tak terpikirkan; K3 menjangkau Klasik; FDE (PDP) menjangkau semuanya. "
     "Menurut penulis ini bukan relativisme: relativitas justru mengandaikan struktur universal sebagai "
     "kerangka acuan. Coba di tab Spektrum."),
    ("rasionalisme-hiper", "Rasionalisme hiperintensional", "epi", "R", 12, "400–401",
     "Hiperintensi adalah intensi terselubung, sebagaimana intensi adalah ekstensi terselubung. 'Joko yakin "
     "2+2=4' berbeda dari 'Joko yakin 4=4' karena ada dunia takmungkin tempat 2+2≠4. Impossibilia seperti "
     "persegi bulat bisa diakses a priori dari LP dan FDE, tidak dari Klasik. Akses itu hanya mungkin secara "
     "a priori, sehingga naturalisme moderat Sher harus diganti."),

    # ── Sintesis ──────────────────────────────────────────────
    ("konstruksionisme", "Konstruksionisme logis", "sintesis", "C", 13, "402–403, 446",
     "Gabungan hipotesis spektrum, realisme hiperintensional, dan rasionalisme hiperintensional. Seluruh "
     "spektrum bisa dideskripsikan ulang secara a priori ke dalam satu sistem proposisi, meski tak berhubungan "
     "kausal dengan semesta fisik. Kosmologi dalam arti harfiah: logos sebagai kosmos, bukan logos tentang kosmos."),
    ("kerucut", "Model kerucut", "sintesis", "C", 14, "403–405",
     "Empat model dunia (Diagram 8.5): (a) piramida terbalik sains terpadu Oppenheim–Putnam, (b) jaring Quine, "
     "(c) banyak jaring yang dihubungkan nalar a priori, (d) kerucut. Dalam kerucut, dunia Klasik dipetakan ke "
     "FDE dan seterusnya sampai dunia primitif berlogika paling umum di ujung bawah. Dari satu elips semesta "
     "tampak sebagai himpunan dunia; dari ujung kerucut, sebagai struktur formal. Demarkasi sains pun relatif "
     "terhadap dunia yang dipilih."),
    ("muara", "Pertanyaan muara", "sintesis", "C", 15, "401–402",
     "Adakah proposisi a priori yang berlaku di seluruh dunia mungkin dan takmungkin? Dalam terang spektrum, "
     "pertanyaannya menjadi: adakah proposisi yang dapat dinyatakan oleh semua sistem logika dalam spektrum? "
     "Menurut penulis, jawabannya baru bisa diberikan setelah peta spektrum lengkap."),
    ("mathesis", "Mathesis universalis", "sintesis", "C", 16, "405, 446–447",
     "Ujung kerucut adalah calon sains universal: pengetahuan formal-a priori tentang struktur sembarang dunia. "
     "Bila realisme, rasionalisme, dan konstruksionisme hiperintensional benar, filsafat bisa memberi penafsiran "
     "terpadu atas aneka argumennya. Inilah mathesis universalis Descartes dan Leibniz, yang digarap di Bab IX–X. "
     "Lihat tab Mathesis."),

    # ── Catatan kritis (bukan isi buku) ───────────────────────
    ("k-isomorfisme", "Isomorfis dalam arti apa?", "kritik", "C", 8, "",
     "Antara himpunan tanpa struktur, 'isomorfis' hanya berarti ada bijeksi, yaitu jumlah anggotanya sama. "
     "Untuk menyimpulkan bahwa logika = struktur dunia, perlu pemetaan yang menjaga struktur, misalnya relasi "
     "konsekuensi yang berpadanan dengan inklusi himpunan dunia. Di hlm. 377 pemetaan itu belum ditunjukkan."),
    ("k-hemat", "Hemat jenis, bukan jumlah", "kritik", "C", 9, "",
     "Primitifnya satu, tetapi dunia turunannya tak terhingga. Kalau dunia-dunia itu nyata, ontologinya hemat "
     "secara kualitatif (jenis objek), bukan kuantitatif (jumlah objek), memakai pembedaan David Lewis."),
    ("k-dua-dunia", "Dua arti 'dunia'", "kritik", "C", 10, "",
     "S berisi dunia-mungkin, tetapi seluruh spesifikasi ⟨S,R,K,N,T⟩ juga disebut 'dunia'; dalam teori model "
     "yang satu titik, yang lain model utuh. Kalau keduanya disamakan, muncul paradoks bergaya Cantor (mirip "
     "paradoks Kaplan): setiap himpunan bagian D bisa menjadi S suatu spesifikasi, dan setiap spesifikasi adalah "
     "anggota D, sehingga D punya anggota sebanyak himpunan bagiannya sendiri. Kalau dibedakan, spesifikasi nol "
     "berarti 'tak ada dunia', bukan 'dunia yang kosong', dan jawaban atas Lewis meleset."),
    ("k-lp", "LP → FDE, 'dan sebaliknya'?", "kritik", "L", 11, "",
     "Hlm. 398–399 menyebut akses a priori dari PDP ke LP 'dan sebaliknya'. Tetapi dari LP celah nilai tak "
     "terpikirkan, jadi LP tak menjangkau seluruh dunia FDE. Akses timbal balik itu tampaknya hanya berlaku untuk "
     "proposisi tertentu (kontradiksi), sehingga akses relatif per proposisi, bukan hanya per dunia. Tab "
     "Spektrum menghitungnya."),
    ("k-tentang", "Bernalar tentang vs di dalam", "kritik", "C", 11, "",
     "Buku ini ditulis dengan metabahasa yang tampaknya klasik, tetapi tetap bisa mendeskripsikan dunia LP dengan "
     "rapi. Kalau begitu, dalam arti apa logika Klasik 'buta'? Dan dari koordinat mana spektrum utuh "
     "dideskripsikan? Ini juga menentukan logika apa yang mengatur 'kerangka acuan universal' di hlm. 400."),
    ("k-benacerraf", "Dilema Benacerraf", "kritik", "R", 13, "",
     "Spektrum tidak berhubungan kausal dengan semesta fisik (hlm. 403). Bagaimana kita bisa tahu tentang "
     "sesuatu yang tak berhubungan kausal dengan kita? Perlu dicek apakah §8.4.2 (antisipasi sanggahan) "
     "menjawabnya; halaman itu belum terbaca."),
    ("k-tanpa-tautologi", "K3 dan FDE tanpa tautologi", "kritik", "R", 15, "",
     "Beri semua atom nilai 'tidak benar, tidak salah', maka semua formula ikut bernilai begitu. Jadi K3 dan FDE "
     "tak punya satu pun kebenaran logis (diperiksa brute force di tab Spektrum). Yang tersisa di seluruh "
     "spektrum paling banter inferensi seperti P ∧ Q ⊨ P. Pelajaran Erlangen: makin besar grupnya, makin sedikit "
     "invariannya."),
    ("k-bahasa-kosong", "Spesifikasi nol menjawab muara", "kritik", "L", 15, "",
     "Spesifikasi nol punya nol peubah dan nol tetapan logis, jadi bahasanya kosong: tak satu proposisi pun bisa "
     "dinyatakan di sana. Dengan rumusan penulis sendiri di hlm. 402, jawaban pertanyaan muara langsung 'tidak "
     "ada'. Mathesis universalis harus berupa pengetahuan tentang struktur, dan kita kembali ke soal metabahasanya."),
    ("k-ersatz", "Ersatzisme, bukan Lewis", "kritik", "R", 16, "",
     "Dunia sebagai spesifikasi struktur formal adalah objek abstrak: itu ersatzisme, bukan realisme modal Lewis "
     "yang dunianya konkret (catatan kaki 32 sendiri menunjukkan bedanya). Selain itu, T3 (Lewis + Chalmers) "
     "belum memuat dunia takmungkin; label 'hiperintensional' baru datang dari spektrum."),
]

# (dari, ke, label)
RELASI = [
    ("holisme", "krisis", "membingkai"),
    ("krisis", "tantangan-meta", "memunculkan"),
    ("krisis", "tantangan-epi", "memunculkan"),
    ("tantangan-meta", "frege", "dijawab parsial"),
    ("tantangan-meta", "resnik", "dijawab parsial"),
    ("tantangan-meta", "sher-in-re", "dijawab parsial"),
    ("frege", "masalah-meta", "terjatuh pada"),
    ("resnik", "masalah-meta", "terjatuh pada"),
    ("sher-in-re", "masalah-meta", "terjatuh pada"),
    ("tantangan-epi", "rasionalisme-ekstrem", "dijawab parsial"),
    ("tantangan-epi", "naturalisme-ekstrem", "dijawab parsial"),
    ("tantangan-epi", "naturalisme-moderat", "dijawab parsial"),
    ("rasionalisme-ekstrem", "masalah-epi", "terjatuh pada"),
    ("naturalisme-ekstrem", "masalah-epi", "terjatuh pada"),
    ("naturalisme-moderat", "masalah-epi", "terjatuh pada"),
    ("masalah-meta", "struktur", "diatasi dengan"),
    ("struktur", "isomorfisme", "dispesifikasi"),
    ("lewis", "realisme-hiper", "bahan T1"),
    ("isomorfisme", "realisme-hiper", "membenarkan"),
    ("sher-in-re", "realisme-hiper", "kendalanya diatasi"),
    ("struktur", "spesifikasi-nol", "diisi nol"),
    ("masalah-epi", "keterpikiran", "berangkat dari"),
    ("keterpikiran", "segitiga", "diformalkan"),
    ("kripke", "segitiga", "meruntuhkan"),
    ("segitiga", "dwimatra", "dipulihkan"),
    ("dwimatra", "hiperintensi", "diperluas"),
    ("hiperintensi", "relativitas-akses", "menghasilkan"),
    ("relativitas-akses", "rasionalisme-hiper", "membentuk"),
    ("naturalisme-moderat", "rasionalisme-hiper", "digantikan oleh"),
    ("realisme-hiper", "konstruksionisme", "bersama"),
    ("rasionalisme-hiper", "konstruksionisme", "bersama"),
    ("konstruksionisme", "kerucut", "digambarkan"),
    ("kerucut", "muara", "ujungnya"),
    ("muara", "mathesis", "syarat"),
    ("kerucut", "mathesis", "ujung = sains universal"),
    # catatan kritis
    ("k-isomorfisme", "isomorfisme", "menyoal"),
    ("k-hemat", "realisme-hiper", "menyoal"),
    ("k-dua-dunia", "spesifikasi-nol", "menyoal"),
    ("k-dua-dunia", "isomorfisme", "menyoal"),
    ("k-lp", "relativitas-akses", "menyoal"),
    ("k-tentang", "relativitas-akses", "menyoal"),
    ("k-benacerraf", "konstruksionisme", "menyoal"),
    ("k-tanpa-tautologi", "muara", "menjawab"),
    ("k-bahasa-kosong", "muara", "menjawab"),
    ("k-bahasa-kosong", "spesifikasi-nol", "memakai"),
    ("k-ersatz", "mathesis", "menyoal"),
    ("k-ersatz", "lewis", "menyoal"),
]

TUR = [
    "krisis", "holisme", "tantangan-meta", "frege", "resnik", "sher-in-re", "masalah-meta",
    "struktur", "isomorfisme", "k-isomorfisme", "realisme-hiper", "k-hemat",
    "tantangan-epi", "rasionalisme-ekstrem", "naturalisme-ekstrem", "naturalisme-moderat", "masalah-epi",
    "keterpikiran", "segitiga", "kripke", "dwimatra", "hiperintensi", "relativitas-akses",
    "k-lp", "k-tentang", "rasionalisme-hiper", "konstruksionisme", "k-benacerraf", "kerucut",
    "muara", "k-tanpa-tautologi", "spesifikasi-nol", "k-dua-dunia", "k-bahasa-kosong",
    "lewis", "mathesis", "k-ersatz",
]

# ── Spektrum ──────────────────────────────────────────────────
LOGIKA_INFO = {
    "klasik": ("Klasik", "Dua nilai: benar dan salah. Setiap proposisi tepat satu di antaranya."),
    "k3": ("K3", "Logika tiga nilai Kleene (kuat). Mengizinkan celah: proposisi yang tidak benar dan tidak salah."),
    "lp": ("LP", "Logika Paradoks (Priest). Mengizinkan luapan: proposisi yang benar sekaligus salah. "
                 "Tidak ada di Diagram 8.4; ditambahkan dari teks hlm. 398."),
    "fde": ("FDE", "First Degree Entailment, di buku: Pengharusan Derajat Pertama (PDP). Logika empat nilai "
                   "Belnap–Dunn: mengizinkan celah dan luapan sekaligus."),
}
NAMA_NILAI = {"t": "benar", "f": "salah", "b": "benar sekaligus salah", "n": "tidak benar, tidak salah"}

NOL = {
    "judul": "Ø · Spesifikasi nol",
    "ket": "Hlm. 444: nol dunia, nol relata, nol nilai, nol fungsi penafsiran. Karena tak ada peubah maupun "
           "tetapan logis, tak satu formula pun bisa ditulis, jadi tak ada yang bisa dihitung di sini. Itu "
           "sendiri jawaban atas pertanyaan muara: tak ada proposisi yang dapat dinyatakan oleh semua sistem.",
}

CATATAN_SPEKTRUM = [
    "Panah dihitung dengan satu aturan: logika L menjangkau logika M jika semua nilai M tersedia di L, "
    "sehingga setiap dunia M juga bisa dipikirkan dari L. Hasilnya cocok dengan Diagram 8.4 (hlm. 399).",
    "Hlm. 398–399 menyebut akses dari PDP ke LP 'dan sebaliknya'. Hitungan menunjukkan LP tidak menjangkau "
    "dunia FDE yang bercelah; timbal baliknya hanya berlaku untuk proposisi seperti kontradiksi.",
]

# ── Matriks dwimatra (Tabel 8.3) ──────────────────────────────
MATRIKS = {
    "proposisi": [
        {
            "id": "hesperus",
            "teks": "Hesperus, sejauh ada, tampak di sore hari",
            "hlm": "395–396",
            "dunia": [
                {"id": "A", "ket": "Bintang senja bernama Hesperus."},
                {"id": "B", "ket": "Bintang senja ada, tetapi bernama Lintang Panjer Sore."},
            ],
            "nilai": [["1", "0"], ["0", "1"]],
            "c": {"ket": "Ilustrasi, bukan dari buku: dunia LP tempat bintang senja tampak sekaligus tak tampak.",
                  "cc": "b"},
        },
        {
            "id": "aritmetika",
            "teks": "2 + 2 = 4",
            "hlm": "395, 400",
            "dunia": [
                {"id": "A", "ket": "Dunia aktual."},
                {"id": "B", "ket": "Dunia-mungkin lain mana pun."},
            ],
            "nilai": [["1", "1"], ["1", "1"]],
            "c": {"ket": "Dunia takmungkin dengan hukum aritmetika lain, tempat 2+2≠4 (hlm. 400).",
                  "cc": "0"},
        },
    ],
    "mode": {
        "sekunder": "Konteks pengutaraan dikunci, lalu dunia lain dinilai dari sana: evaluasi horizontal (per baris). "
                    "Inilah keniscayaan versi Kripke, niscaya sejauh dilihat dari dunia aktual. Ketuk judul baris "
                    "untuk berpindah dunia aktual.",
        "primer": "Setiap dunia dianggap sebagai yang aktual dan dinilai dengan ukurannya sendiri: evaluasi diagonal. "
                  "Proposisi a priori adalah proposisi yang diagonalnya benar di semua dunia, juga setelah dunia baru "
                  "ditambahkan (Chalmers 2006, 61).",
        "c": "Dengan dunia takmungkin C: dari dunia klasik A dan B, sel ke C kosong (∅), karena hiperintensi sekunder "
             "selalu kosong. Diagonal C selalu berisi, karena dunia takmungkin dinilai dengan logikanya sendiri "
             "(hlm. 398). Sel dari C ke A dan B tidak dibahas buku (·).",
    },
    "lapis": [
        ("ekstensi", "Ekstensi", "proposisi → dunia aktual"),
        ("i-sekunder", "Intensi sekunder", "dunia-mungkin-sebagai-kontrafaktual → ekstensi"),
        ("i-primer", "Intensi primer", "dunia-mungkin-sebagai-aktual → ekstensi"),
        ("h-sekunder", "Hiperintensi sekunder", "dunia-takmungkin-sebagai-kontrafaktual → ekstensi (selalu kosong)"),
        ("h-primer", "Hiperintensi primer", "dunia-takmungkin-sebagai-aktual → ekstensi (selalu berisi)"),
    ],
}

# ── Heksagram mathesis universalis (Diagram 9.2) ──────────────
HEKSA = {
    "simpul": [
        {"id": "spektra", "judul": "Hipotesis spektra logika tertata", "jenis": "bahan", "sudut": -90,
         "hlm": "Bab VII; 402",
         "teks": "Semua sistem logika tersusun dalam satu spektrum yang tertata, dimodelkan pada Program Erlangen."},
        {"id": "chalmers", "judul": "Rasionalisme modal (Chalmers)", "jenis": "bahan", "sudut": 30,
         "hlm": "387–396; 446",
         "teks": "Dibaca secara epistemologis: apa yang mungkin dibayangkan ada di suatu dunia logis yang mungkin, "
                 "dan apa yang tak mungkin dibayangkan ada di suatu dunia logis yang takmungkin."},
        {"id": "lewis", "judul": "Realisme modal (Lewis)", "jenis": "bahan", "sudut": 150,
         "hlm": "444–446",
         "teks": "Dunia-mungkin sungguh ada. Bagi Lewis, dunia adalah jumlah maksimal objek yang saling terkait "
                 "secara spasio-temporal."},
        {"id": "t1", "judul": "Realisme hiperintensional", "jenis": "tesis", "sudut": 210, "induk": ["spektra", "lewis"],
         "hlm": "Bab VIII; 446",
         "teks": "T1 · Spektrum + realisme modal: ada dunia-mungkin (dunia intensional) dan dunia logis takmungkin "
                 "(dunia hiperintensional) yang diturunkan dari sistem-sistem logika."},
        {"id": "t2", "judul": "Rasionalisme hiperintensional", "jenis": "tesis", "sudut": -30, "induk": ["spektra", "chalmers"],
         "hlm": "Bab VIII; 446",
         "teks": "T2 · Spektrum + rasionalisme modal: logika memiliki akses a priori ke dunia-dunia mungkin dan "
                 "takmungkin."},
        {"id": "t3", "judul": "Konstruksionisme hiperintensional", "jenis": "tesis", "sudut": 90, "induk": ["lewis", "chalmers"],
         "hlm": "446; rinciannya Bab X",
         "teks": "T3 · Realisme modal + rasionalisme modal: seluruh dunia mungkin dan takmungkin dalam spektrum dapat "
                 "dikonstruksi a priori hanya dengan konstanta logis dari sistem yang tepat dan sembarang peubah "
                 "logis sebagai datum."},
        {"id": "pusat", "judul": "Mathesis universalis", "jenis": "pusat", "sudut": None,
         "hlm": "446–447",
         "teks": "Jika ketiga tesis benar, ada cara memberi penafsiran terpadu atas aneka argumen filsafat dan "
                 "memetakan masalah-masalahnya secara lebih terintegrasi. Descartes memaknainya sebagai matematika "
                 "universal; Leibniz melangkah lebih jauh menjadikannya disiplin logiko-matematis yang mendasari "
                 "filsafat (catatan kaki 34)."},
    ],
    "konteks": [
        {"judul": "Ars combinatoria", "kritik": False,
         "teks": "Memasangkan tiga prinsip berdua-dua adalah teknik Ramon Llull, sumber De Arte Combinatoria (1666) "
                 "karya Leibniz. Diagram ini, sengaja atau tidak, mengulang gerak itu."},
        {"judul": "Dari sudut Le Pli", "kritik": False,
         "teks": "Leibniz menyingkirkan dunia-dunia yang tak kompossibel; Deleuze membiarkannya hidup berdampingan "
                 "dalam satu chaosmos. Penulis menerima dunia takmungkin seperti Deleuze, tetapi menyatukannya di satu "
                 "ujung kerucut, jadi pada akhirnya lebih dekat ke Leibniz."},
        {"judul": "Ersatzisme, bukan Lewis", "kritik": True,
         "teks": "Dunia sebagai spesifikasi struktur formal adalah objek abstrak, bukan dunia konkret Lewis. Dan T3 "
                 "tanpa spektrum belum memuat dunia takmungkin, jadi label hiperintensionalnya belum terbenarkan."},
    ],
}
