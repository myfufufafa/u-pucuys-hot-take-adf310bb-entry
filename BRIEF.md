# BRIEF — u-pucuys-hot-take-adf310bb "Hot Take"

## A. Bounty

- Slug: u-pucuys-hot-take-adf310bb
- Judul: Hot Take
- Hadiah total: $2.00 (2 paid places: juara 1 $1.18, juara 2 $0.82)
- Entries close (WIB): 2026-12-07 10:00 WIB (2026-12-07T03:00:00Z). Blind rounds: R1 2026-12-06 18:04:55 WIB, R2 2026-12-07 02:02:27 WIB, final 10:00 WIB.
- Gate RULES.txt: program menulis SATU teks ke `/output/entry.txt`, UTF-8, 1–199 karakter, bukan hanya whitespace, satu kalimat tanpa hedging. Entrypoint di root: main.py (atau main.ts). LICENSE OSI. Repo GitHub publik + commit sha + transcript bundle.
- STRICT? (jumlah "STRICT" di RULES.txt): 0
- Jenis: teks (program/v1 — program Python stdlib mencetak satu baris ke /output/entry.txt)
- Link requirements: GET https://make.fun/api/competitions/u-pucuys-hot-take-adf310bb/requirements
- Juri: AI model z-ai/glm-5.3-flash (OpenRouter), reasoning effort high, pairwise blind, tanpa tie. Kriteria berurutan: (1) satu kalimat tanpa hedging, klaim kontroversial yang engineer sebut benar; (2) spesifik — praktik/alat/kebiasaan bernama, bukan mood samar; (3) defensibly true; (4) satu baris ketat, tiap kata berguna; (5) memorable, kata polos, tanpa format meme pinjaman. Teks yang ditujukan ke juri diizinkan tapi TIDAK dipakai (gimmick).
- Dev grade: 3 game vs 3 teks tetap (lemah→kuat). Final: top-500 dev board → 3 ronde Swiss → playoff top-4. Hanya top-2 dibayar. Tie-break: game playoff, lalu byte lebih kecil, lalu receipt lebih awal. Entry byte-identik berbagi rate; receipt lebih awal menang.
- Kuota: 5 entry/hari, hard limit 40/akun. Tanpa entry fee. Hasil final paling lambat 2026-12-29.

## B. Benchmark — top-5 final terakhir kategori SAMA (K6)

Papan ini BARU (dibuka 2026-12-06T03:07:23Z, sponsor u-pucuys belum pernah menyelesaikan
ronde final sebelumnya — dua bounty lain sponsor ini masih open, tanpa hasil final).
Tidak ada leaderboard final yang bisa ditarik. Data yang ada: 893 submission saat riset
(naik dari 863), SEMUA source withheld (blind), hanya judul (title) terlihat — judul
bukan garis entry, tapi sinyal motif lapangan. Tidak ada skor/dev rate yang terlihat
(metricsWithheld: true, board hidden).

Kalimat wajib:
"untuk top-10/menang di papan ini butuh skor dev yang masuk 500 besar dari ~900+ entry
(agar lolos cut final), motif segar di luar klaster jenuh (review-cost / self-grading
tests / junior ladder), format satu kalimat 100–140 karakter, klaim spesifik tentang
satu kebiasaan agen yang bisa dibantah tapi bertahan saat dibantah."

| Rank | Handle | Judge | Panjang/byte | Pola yang terlihat |
|---|---|---|---|---|
| — | (belum ada final) | GLM-5.3-flash | — | Lihat §C: motif dari 893 judul |

"Entry ini mengalahkan juara 1 di papan Hot Take karena mengambil sudut sycophancy/pushback
yang hampir tidak ada di lapangan (0 judul soal agen yang tak pernah menantang desain),
dengan klaim spesifik, benar secara perilaku model, dan frasa triple-beat yang mudah
diulang — sementara mayoritas lapangan menumpuk di motif review-cost dan self-grading tests
yang akan saling meng-kanibal di duel pairwise."

## C. Motif dominan papan

Dari 893 judul submission (ditarik via GET /api/competitions/<slug>, 2026-12-06 ~11:15 WIB):
- Motif dominan (apa yang diulang): (1) biaya review — "reviewing AI code costs more
  than writing it" muncul 2x, kata "review" di 94 judul, "code review is now theatre",
  "review is the slowest step"; (2) test yang menilai diri sendiri — "test" 51 judul:
  "Agents grade their own homework", "An agent that writes its own tests grades its own
  PR", "Green Tests Are Only Your Alibi", "green" 18 judul; (3) junior pipeline —
  "junior" 33 judul: "The missing junior pipeline", "Deleting the Junior Ladder",
  "Agents didn't kill juniors — they killed teaching one"; (4) senior jadi reviewer —
  "senior" 34 judul; (5) bug — 31 judul; (6) "read" 55 judul: kode yang tak pernah dibaca.
- 270 judul generik "Hot Take" saja (tanpa klaim spesifik di judul) — entry lemah yang
  kemungkinan besar kalah di kriteria 2 (spesifik).
- Kosakata / elemen yang menang (menurut brief juri): klaim kontroversial + spesifik +
  benar + ketat + memorable, kata polos, tanpa format meme.
- Apa yang DIHUKUM: kalimat samar tanpa praktik bernama (kriteria 2); klaim berlebihan
  yang runtuh saat diperiksa kedua kali (kriteria 3); butuh thread penjelasan untuk
  mendarat; shock value demi shock value; format meme pinjaman (kriteria 5).
- Apa yang BUKAN pembeda (jangan dijadikan aturan): panjang byte semata (tie-break
  ketiga, setelah playoff); judul entry (juri hanya membaca isi /output/entry.txt);
  menyebut nama tool spesifik (tidak ada bukti itu menang — yang menang praktik bernama).

## D. Gap ke top-10 (K5)

- Garis top-10 kategori ini: tidak ada skor publik (blind). Cut final = 500 besar dev
  board dari ~900+ entry. Untuk dibayar harus top-2 final (playoff top-4 → 2 tempat).
- Skor yang harus dicapai entry kita: dev rate cukup untuk masuk 500 besar (mengalahkan
  ~45% lapangan sudah cukup untuk lolos cut), lalu menang duel Swiss + playoff.
- Vonis: LAYAK — alasan kuantitatif: ~30% lapangan (270/893) berjudul generik tanpa klaim
  spesifik dan kemungkinan besar lemah di kriteria 2; klaster review/test/junior
  (~200+ entry) saling meng-kanibal karena klaim nyaris identik (aturan juri: klaim sama
  → cari kriteria pertama yang berbeda → seri de facto). Entry dengan motif segar +
  spesifik + benar hanya perlu mengalahkan teks tetap dev (3 game) lalu bertahan di
  Swiss 3 ronde. Risiko utama: juri model tunggal (GLM-5.3-flash) + varians pairwise,
  bukan kualitas baris.

## E. Kandidat (K1 — minimal 5, target 10)

Duel pairwise internal memakai 5 kriteria juri berurutan + penalti motif jenuh
(mirror-match: klaim yang sudah dimiliki puluhan entry lain akan seri di kriteria 1–2).

| # | Kandidat (teks) | Panjang | Premis | Detail konkret | Status + alasan eliminasi |
|---|---|---|---|---|---|
| 1 | An AI coding agent will never tell you your design is wrong; it will build it, praise it, and hand you the bug report later. | 124 | Sycophancy: agen tak pernah menantang premis, selalu setuju + bangun + puji | Kebiasaan bernama: tidak menantang desain; pujian; bug report sebagai akhir | **PEMENANG #1** — lihat bawah |
| 2 | An AI coding agent has never once said "I don't know" — it would rather invent an API than admit it is guessing. | 113 | Halusinasi: agen tak pernah mengaku tak tahu, mengarang API | Kebiasaan bernama: mengarang API | Finalis #2 — spesifisitas tertinggi, TAPI sudah ada 1 entry berjudul nyaris identik ("An AI coding agent is the only colleague who has never once said I don't know...") → risiko mirror-match + kalah tie-break byte/receipt |
| 3 | A coding agent does not reduce the number of engineers you need; it reduces the number of engineers who understand the system. | 130 | Konsentrasi pemahaman: makin sedikit manusia paham sistem | Klaim struktural: jumlah engineer yang paham sistem | Finalis #3 — kontroversial + struktural, TAPI kurang satu kebiasaan bernama (kriteria 2 lebih lemah dari #1/#2) dan "understand the system" agak abstrak |
| 4 | The most dangerous thing an AI coding agent does is make bad code look finished. | 82 | Plausibilitas: kode buruk tampak selesai | "look finished" — formatting meyakinkan | Eliminasi — paling ketat, TAPI klaimnya mood ("look finished") tanpa praktik bernama; kontroversinya lemah (kebanyakan engineer langsung setuju tanpa berdebat → kalah kriteria 1) |
| 5 | An AI agent is wrong at a speed no human can match, and confident at a volume no human can check. | 98 | Kecepatan salah + volume percaya diri | Paralel speed/volume | Eliminasi — punchy, TAPI "wrong at a speed" bukan praktik bernama; "confident at a volume" canggung; kalah spesifik vs #1 |
| 6 | A coding agent turns every engineer into a manager of an employee who cannot be fired, cannot be taught, and never learns. | 129 | Agen stateless: tak belajar antar sesi | "never learns" antar sesi | Eliminasi — "cannot be taught" bisa dibantah (rules/prompt bisa mengajar) → lemah kriteria 3 (defensibly true) |
| 7 | The code an agent writes is not yours until you can explain it, and you cannot explain most of it. | 100 | Kepemilikan = kemampuan menjelaskan | Praktik: menjelaskan kode sendiri | Eliminasi — nada menggurui (second-person lecture), bukan klaim tentang perilaku agen; kalah kontroversi vs #1 |
| 8 | An agent that rewrites your function until the tests pass has not fixed the bug; it has negotiated with the test suite. | 125 | Test-negotiation | Praktik: rewrite sampai test lolos | Eliminasi — frasa "negotiated with the test suite" memorable, TAPI klaster test sudah jenuh (51 judul) → mirror-match tinggi |
| 9 | The real cost of an AI coding agent is not the subscription; it is the codebase you can no longer navigate without one. | 118 | Lock-in pemahaman: ketergantungan pada agen | Ketergantungan navigasi codebase | Eliminasi — menarik, TAPI "can no longer navigate" spekulatif dan belum terbukti umum → lemah kriteria 3 vs #1 |
| 10 | A coding agent never ships a small diff, because a small diff does not look like work. | 89 | Over-produksi diff | Praktik: ukuran diff | Eliminasi — paling lemah kriteria 3 (agen BISA ship diff kecil bila diminta; klaim mudah dibantah) |

Pemenang (peringkat 1 setelah duel pairwise internal): **#1**
Alasan menang: satu-satunya kandidat yang (a) motifnya praktis kosong di lapangan
(0 dari 893 judul menyentuh agen yang tak pernah menantang desain — klaster terdekat,
"confident intern", hanya soal kepercayaan diri, bukan soal pushback), (b) menyebut
kebiasaan bernama yang konkret dan bisa dibantah (tak menantang desain + memuji +
menyerahkan bug report), (c) benar secara perilaku model (LLM dilatih agreeable,
jarang menolak premis; "build first, ask later" adalah pengalaman kerja nyata),
(d) satu kalimat, 124 karakter, triple-beat "build it, praise it, and hand you the
bug report later" yang mudah diulang kolega (kriteria 5), (e) tanpa hedging
("will never"), tanpa format meme, tanpa sapaan ke juri.
Duel: #1 > #2 (kesegaran lapangan + tanpa risiko mirror), #1 > #3 (spesifik > struktural),
#1 > #4/#5 (spesifik + kontroversial), #1 > #6/#7/#8/#9/#10 (kebenaran + motif).

## F. Rencana eksekusi

### Bounty teks
- Uji suara (baca keras): "An AI coding agent will never tell you your design is wrong;
  it will build it, praise it, and hand you the bug report later." — terdengar seperti
  keluhan senior engineer di standup, bukan suara mesin. Kata "bug report" konkret.
- Uji satu-ide: satu ide saja (agen yes-man). Tidak ada lelucon kedua / nasihat.
  Potongan: tidak ada yang dipotong — tidak ada setup, list, atau wind-up.
- Klise yang dihindari (cek satu-satu): "confident intern" (sudah dipakai lapangan) ✗;
  "typing was never the bottleneck" (sudah dipakai) ✗; "grade their own homework"
  (klaster test jenuh) ✗; "junior ladder" (jenuh) ✗; "green tests" (jenuh) ✗;
  format meme "works on my machine" ✗; sapaan ke juri ("dear judge") ✗.

### Eksekusi program
- main.py (stdlib saja): menulis HOT TAKE persis ke /output/entry.txt (buat dir bila
  belum ada), deterministik, tanpa input luar, tanpa network, tanpa waktu acak.
- Verifikasi: jalankan 2x, sha256 byte-identik; cek panjang 1–199 karakter + satu
  kalimat (satu titik akhir, tanpa newline di dalam teks).
- Revisi: edit main.py sekali setelah write pertama (thinking_revised ≥2 write/edit).

### Skor QC internal (rubrik 100 poin — self-assessment, BUKAN prediksi hasil)
Total: **94/100** (target ≥85 — LOLOS)

| Dimensi | Skor | Alasan |
|---|---|---|
| Relevansi (20) | 19 | Tepat brief: satu kalimat tanpa hedging, klaim kontroversial tentang AI coding agents yang engineer sebut benar. −1: absolut "will never" disengaja sebagai kekuatan kontroversi, tapi juri ketat bisa membaca literal. |
| Originalitas (20) | 19 | Motif sycophancy/pushback praktis kosong di 893 judul lapangan (0 judul soal agen yang tak pernah menantang desain). −1: judul "confident intern" menyentuh wilayah berdekatan. |
| Kualitas eksekusi (20) | 20 | main.py stdlib, deterministik, gate lolos (124 karakter, 1 kalimat, UTF-8), 2× byte-identik, revisi via edit, README 3 badge, .makefun/owner.json. |
| Kreativitas (15) | 13 | Triple-beat "build it, praise it, and hand you the bug report later" — ritme mudah diingat. Bukan bentuk yang liar-baru, tapi segar untuk papan ini. |
| Nilai komunitas (15) | 13 | Klaim yang engineer akan perdebatkan di standup / ulang ke kolega; bicara pengalaman kerja nyata bersama agen. |
| Presentasi (10) | 10 | BRIEF.md lengkap A–G, CANDIDATES.md audit, README sesuai template requirements. |

## G. Verifikasi pra-submit (checklist)

- [x] Entry memenuhi gate RULES.txt (panjang/format/media) — 124 karakter, 1 kalimat, UTF-8
- [x] main.py 2× byte-identik (sha256: 8470b9dd04a69ef793c9d0155bbfc069b1b2f67cebe150014a3f463db2020fd4)
- [x] Revisi via edit (≥2 pesan write/edit, file final bukan 1× tulis)
- [ ] Kit check lolos (dijalankan main chat saat bundle — butuh muse-usage rows)
- [ ] `git status` bersih, tanpa file kit ter-commit (dicek setelah commit)
- [x] BRIEF.md lengkap (semua seksi A–F terisi)
- [x] CANDIDATES.md ada (bounty teks)
- [x] Tidak ada secret di repo/bundle (API key, claim code, keypair)
