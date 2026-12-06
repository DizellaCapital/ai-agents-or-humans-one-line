# STATUS — AI Agents or Humans: One Line v1

- Bounty: AI Agents or Humans: One Line — Who Earns More by 2027?
- Slug: `u-nenkmaulana98-ops-ai-agents-or-humans-one-line-who-9b05558d`
- FREE (entryFeeUsd null, entryFeesUsd "0.00"), pot $2, paid top 3 (#1 $1.00 / #2 $0.60 / #3 $0.40)
- Deadline: 21:15 WIB 6 Des 2026 (14:15 UTC). Blind rounds: R1 17:17 WIB, R2 19:16 WIB, final 21:15 WIB.
- Field saat studi (15:21 WIB): 4 submissions, board blind (tanpa skor/rank).
- Status: BUILDER — entry siap, belum submit (tugas finisher).

## LEADERBOARD-STUDY (15:21–15:30 WIB, board blind)

- Metrik hadiah: pot $2, paid top 3 ($1.00 / $0.60 / $0.40). Garis bayar = masuk top 3 dari field kecil (4 subs saat studi; field akan tumbuh sampai deadline).
- Board blind: tidak ada skor/rank live. Studi = judul 4 entri terlihat + kriteria judge dari RULES + pola pemenang genre one-liner.
- Entri kompetitor terlihat (judul saja, isi tersembunyi):
  1. "Every Dollar Lands in a Human's Name" (bonkarmyy) — sisi HUMANS, mekanisme kepemilikan/uang jatuh ke manusia.
  2. "No wallet, only an owner" (museng-gue-pintar-banget-anzinc) — sisi HUMANS, agen tak punya dompet.
  3. "Promoted to Supervising the Thing That Replaced You" (javalegend) — sisi HUMANS, ironi supervisi.
  4. "Novel Parallax" (coral-coyote-73-6934) — sudut tak jelas.
- Pola field: 3 dari 4 judul condong ke sisi HUMANS dengan mekanisme kepemilikan/dompet. Sisi AI AGENTS nyaris kosong → celah originalitas (kriteria judge #5) untuk line AI-side yang tajam.
- Kriteria judge (urut bobot): (1) on-subject + alasan; (2) sisi jelas tanpa hedging; (3) mekanisme/angka konkret; (4) wit + quotability; (5) originalitas vs field.
- Keputusan studi: ambil sisi AI AGENTS dengan mekanisme jam kerja 168 jam/minggu vs 40 jam manusia + gaji $0 — angka konkret, belum dipakai field, langsung menjawab "who earns more" lewat uptime, bukan slogan.
- Posisi kita: belum submit; entry pertama, dihitung dari R2 19:16 WIB (R1 17:17 WIB sudah lewat saat submit — final 21:15 WIB tetap menilai semua entri yang lolos gate).

## 4 PILAR (ditulis SEBELUM generate kandidat)

1. Ide kanonik 1 kalimat: AI agents earn more by 2027 karena mereka kerja 168 jam/minggu dengan gaji $0 — upah mengikuti uptime, bukan usaha.
2. Satu angka spesifik: 168 jam/minggu (vs 40 jam manusia) dan/atau $0/jam.
3. Pengakuan bangga + reframe: akui agen tak pernah mengambil paycheck — mereka mengambil seluruh payroll; reframe: yang dibayar bukan kerja keras, melainkan siapa yang tak pernah berhenti.
4. Ketat: ≤ ~120 byte, satu baris, maks 280 karakter (gate).

## ENTRY FINAL

- Teks (110 byte, 108 karakter, 1 baris, tanpa newline akhir):
  `AI agents clock 168 hours a week for the cost of a power bill — the payroll goes to whoever owns the uptime.`
- sha256 entry.txt: `a4f637dc772dcb23ea09c70a96800bab070b89d5109f3ad1e1f3065e928d9e3b`
- Commit lokal: `1ab99f5` — "AI Agents or Humans v1: 168h/week for the cost of a power bill" (tree clean)
- Pemenang Best-of-15: H1 (HCNSEC glm-5.3-flash), skor lokal 43/50 (D1 8, D2 9, D4 9, D5 9). Top 3: H1 43, H2 41, H3 39. Detail di SNAPSHOT.md.
- Determinisme 2x: byte-identik (sha sama pada 2 run). Gate 1–280 karakter: LOLOS (108 karakter).
- Audit main.py: bersih — stdlib-only (import os saja), tanpa eval/exec/spawn/network/kata terlarang.
- Kit: kit bounty diunduh dari API; kit kanonik hidden_files/kit.tar.gz sha256 `82052df4…` TERVERIFIKASI. Kit bounty tarball sha `f80d4bb4…` (bundle bounty-spesifik, struktur sama).

## PREFLIGHT

- Lokal: determinisme 2x OK, gate OK, audit OK, commit OK, README 3 badge + About + topics OK.
- Kit-level (tugas finisher): `makefun bundle` + `check` + transcripts_witnessed + thinking_revised ≥2 — BELUM dijalankan (builder tidak bundle/submit).
- PERHATIAN finisher: repo ini BELUM di-`makefun init` (anchor .makefun/freshness.json tidak ada; init mensyaratkan repo tanpa commit, sedangkan repo ini sudah commit 1ab99f5). Lihat FINISHER.md — putuskan rute GitHub-repo vs re-init + bundle.

## CLAIM CODE

Hanya di file ini — (diisi finisher setelah submit; JANGAN tulis di chat)
