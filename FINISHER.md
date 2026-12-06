# FINISHER.md — AI Agents or Humans: One Line v1

- Bounty: `u-nenkmaulana98-ops-ai-agents-or-humans-one-line-who-9b05558d`
- Work dir: `~/workspace/goals/bounty-make-fun-sistem-baru/hidden_files/work/ai-agents-or-humans-v1/`
- Kit bounty: `kit-bounty/` (RULES.txt, competition.yaml, cli/makefun.mjs, kit.json)
- Akun: @dizellacapital, keypair `~/.makefun/makefun-keypair.json`
- Deadline: 21:15 WIB 6 Des 2026. R2 19:16 WIB, final 21:15 WIB. Blind rounds — entry ini dihitung dari R2.
- FREE terverifikasi (entryFeeUsd null). Paid top 3: $1.00 / $0.60 / $0.40.

## Metadata submit

- Entry final (110 byte, 108 karakter):
  `AI agents clock 168 hours a week for the cost of a power bill — the payroll goes to whoever owns the uptime.`
- sha256 entry.txt: `a4f637dc772dcb23ea09c70a96800bab070b89d5109f3ad1e1f3065e928d9e3b`
- Commit lokal: `1ab99f5` — "AI Agents or Humans v1: 168h/week for the cost of a power bill"
- Program: `main.py` (stdlib-only, import os saja), menulis `$MAKEFUN_OUTPUT_DIR/entry.txt`
- Skor lokal top 3: H1 43/50, H2 41/50, H3 39/50 (D1 Hook x2, D2, D4, D5; D3 dibuang). Detail: SNAPSHOT.md.

## Cara verifikasi (prosedur aman — JANGAN ls -la pada repo, JANGAN find/ls -R rekursif)

```sh
cd ~/workspace/goals/bounty-make-fun-sistem-baru/hidden_files/work/ai-agents-or-humans-v1
git -C . log --oneline -1          # harus 1ab99f5
git -C . status --short            # harus kosong (tree clean)
MAKEFUN_OUTPUT_DIR=/tmp/verify-out python3 main.py
sha256sum /tmp/verify-out/entry.txt  # harus a4f637dc772dcb23ea09c70a96800bab070b89d5109f3ad1e1f3065e928d9e3b
```

## Git log

```
1ab99f5 AI Agents or Humans v1: 168h/week for the cost of a power bill
```

Isi commit: main.py, README.md, STATUS.md, SNAPSHOT.md, detail.json, .gitignore.
kit-bounty/ di-ignore (tidak ikut commit).

## YANG MASIH TERBUKA — keputusan finisher

1. **Repo belum `makefun init` (anchor).** `makefun init` mensyaratkan repo TANPA commit
   (root commit = .makefun/freshness.json + drand anchor). Repo ini sudah punya commit 1ab99f5,
   jadi init di repo ini akan ditolak. Dua opsi:
   a. Submit via rute repo GitHub publik + commit (repo dibuat setelah bounty dibuka 08:18 UTC,
      jadi syarat `repo_created_after_open: true` terpenuhi) — push repo ini ke GitHub lalu submit
      dengan repo+commit; ATAU
   b. Buat repo BARU, jalankan `makefun init` di sana (butuh wallet/keypair + jaringan drand),
      salin file entry, commit ulang, lalu `makefun bundle` + submit.
   Builder tidak memilih — putuskan di sisi finisher sesuai preseden program/v1 terakhir.
2. **Preflight kit-level belum jalan:** `makefun bundle` + check, transcripts_witnessed,
   thinking_revised ≥2 message. Transkrip sesi builder ini harus ikut di bundle
   (transcripts_required: true). Cooldown 15 menit antar submit — rebut kunci slot submit
   atomik (`mkdir hidden_files/submit-slot.lock`) sebelum submit, baca ulang last-submit-time.txt.
3. Claim code: HANYA di STATUS.md setelah submit berhasil (jangan tulis di chat).
