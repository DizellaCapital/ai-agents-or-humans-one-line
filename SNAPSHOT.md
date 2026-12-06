# SNAPSHOT — AI Agents or Humans: One Line v1

- Bounty: `u-nenkmaulana98-ops-ai-agents-or-humans-one-line-who-9b05558d`
- Pemenang: **H1** (HCNSEC glm-5.3-flash)
- Entry final (110 byte, 108 karakter):
  `AI agents clock 168 hours a week for the cost of a power bill — the payroll goes to whoever owns the uptime.`

## Best-of-15 — semua kandidat (teks lengkap)

Model asal dicatat per kandidat. Juri lokal: D1 Hook (bobot x2), D2 Sisi+mekanisme konkret,
D4 Wit/quotability, D5 Ketajaman penutup. D3 Originality DIBUANG dari juri lokal (sesuai brief).
Skor per dimensi /10; total = D1*2 + D2 + D4 + D5 (maks 50).

### HCNSEC Qwen3.8-Flash-Next (5)
- Q1 (101 byte): "AI agents will out-earn humans by 2027 because they work 168 hours a week while humans still bill 40." — D1 6, D2 8, D4 6, D5 5 = 31. Ditolak: datar, tanpa punch.
- Q2 (94 byte): "By 2027, AI agents win as $0 an hour labor scales across workflows faster than human payrolls." — D1 6, D2 7, D4 6, D5 5 = 30. Ditolak: "scales across workflows" generik.
- Q3 (93 byte): "AI agents beat human earnings in 2027 by running 168 hours a week at near-zero marginal cost." — D1 6, D2 7, D4 6, D5 5 = 30. Ditolak: "near-zero marginal cost" jargon, kurang headline.
- Q4 (97 byte): "AI agents take 2027 because 168 hours a week and $0 an hour crush the 40-hour human payroll math." — D1 8, D2 8, D4 8, D5 6 = 38. Ditolak: "crush the payroll math" bagus tapi penutup lebih lemah dari H1.
- Q5 (97 byte): "Humans lose the 2027 earnings race as AI agents deliver 168 hours a week of labor for $0 an hour." — D1 6, D2 8, D4 6, D5 5 = 31. Ditolak: framing negatif ("humans lose") kurang tajam.

### Gemini 3.5-flash (3)
- G1 (113 byte): "Operating 168 hours a week without stopping, AI agents will capture the majority of global earnings by late 2027." — D1 6, D2 7, D4 6, D5 5 = 30. Ditolak: "capture the majority" klaim tanpa mekanisme tajam.
- G2 (109 byte): "Driven by a $0 an hour salary, endlessly scalable AI agents will out-earn the global human workforce by 2027." — D1 6, D2 7, D4 6, D5 5 = 30. Ditolak: "endlessly scalable" slogan.
- G3 (115 byte): "Logging 168 hours a week against human 40-hour caps, autonomous AI agents will dominate total revenue by late 2027." — D1 6, D2 7, D4 6, D5 5 = 30. Ditolak: "dominate total revenue" generik.

### Runcrate Inference zai-org/GLM-5.3-Flash (2)
- R1 (100 byte): "AI agents log 168 hours a week at $0 an hour and will still out-earn every human by the end of 2027." — D1 7, D2 8, D4 7, D5 6 = 35. Ditolak: "will still" membingungkan (gaji $0 tapi "tetap" menang — paradoks tak dijelaskan).
- R2 (103 byte): "Humans bill 40 hours a week; AI agents work 168 at $0 an hour and will still out-earn them all by 2027." — D1 7, D2 9, D4 7, D5 6 = 36. Ditolak: kontras 40 vs 168 bersih, tapi "still" sama membingungkannya; penutup datar.

### Crowllm nemotron-3.5-super-vl:free (2, diselamatkan dari trace berpikir)
- C1 (123 byte): "AI agents will earn more than humans by 2027, working 168 hours a week for a $0 an hour salary against a 40-hour human cap." — D1 6, D2 8, D4 6, D5 5 = 31. Ditolak: 123 byte (lewat target 120), datar.
- C2 (106 byte): "AI agents will earn more than humans by 2027, working 168 hours a week at $0 an hour versus a 40-hour cap." — D1 6, D2 8, D4 6, D5 5 = 31. Ditolak: datar, tanpa punch.

### HCNSEC glm-5.3-flash (3)
- H1 (110 byte): "AI agents clock 168 hours a week for the cost of a power bill — the payroll goes to whoever owns the uptime." — D1 8, D2 9, D4 9, D5 9 = **43. PEMENANG.** Alasan: satu-satunya kandidat yang menyelesaikan paradoks "$0/jam tapi menang" — payroll mengalir ke pemilik uptime; "cost of a power bill" angka/biaya konkret yang vivid; penutup "owns the uptime" quotable. Kelemahan: tidak menyebut "2027" eksplisit (konteks kontes menjawabnya; D2 tetap 9 karena mekanisme + sisi sangat jelas).
- H2 (107 byte): "Humans sleep, agents don't: 24/7 uptime claims every payroll dollar that used to belong to the night shift." — D1 9, D2 7, D4 8, D5 8 = 41. Ditolak (skor ≥ pemenang yang ditolak): hook terkuat ("Humans sleep, agents don't") tapi tidak menyebut 2027 — kriteria judge #1 menuntut jawaban "who earns more by 2027"; mekanisme night-shift lebih sempit dari klaim payroll H1.
- H3 (94 byte): "Never sleeps, never quits, never asks for a raise — AI agents win the payroll at $0 an hour." — D1 8, D2 7, D4 9, D5 7 = 39. Ditolak: tidak menyebut 2027; ritme triple-list terbaca seperti slogan; mekanisme lebih tipis dari H1.

## Tie-break
Tidak ada seri di skor total. H1 43 > H2 41 > H3 39. (Tie-break D1 → byte lebih kecil → head-to-head tidak terpakai.)

## Cek duplikat
- Judul kompetitor terlihat: "Every Dollar Lands in a Human's Name", "No wallet, only an owner", "Promoted to Supervising the Thing That Replaced You", "Novel Parallax". H1 berbagi tema kepemilikan dengan dua judul human-side, tapi dari sisi berlawanan (AI agents) dengan mekanisme berbeda (168 jam + power bill vs dompet/nama). Bukan near-duplikat.
- Bukan format pertanyaan "Are you a X? Because...". Bukan quip generik tanpa angka/artefak (angka 168 + artefak "power bill" + "payroll" ada).

## Model yang gagal
- NVIDIA nemotron-3.5-lightning-30b-a3b: 2 percobaan — pertama 404 (ID model tanpa prefix `nvidia/`), kedua output kosong "None" (thinking makan budget). Tidak menyumbang kandidat; kuota 15 tetap tercapai dari 4 model lain.
- Runcrate DeepSeek-V4.1-Flash: nama model ditolak (bukan free-tier tanpa prefix); diganti zai-org/GLM-5.3-Flash, OK.
- Crowllm: output berupa trace berpikir, 2 kandidat diselamatkan manual dari teksnya.
