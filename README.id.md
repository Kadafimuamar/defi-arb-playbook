# Arbitrase DeFi, Diukur dengan Benar — Playbook & Laporan Pindai

**[English](README.md) | [Bahasa Indonesia](README.id.md)**

[![Lisensi](https://img.shields.io/badge/license-see%20LICENSE-lightgrey)](LICENSE)
[![Chain dipindai](https://img.shields.io/badge/chains%20scanned-4-blue)](#hasil-jujur)
[![Metode](https://img.shields.io/badge/method-optimal%20size%20%2B%20net%20accounting-green)](PLAYBOOK.md)
[![Order](https://img.shields.io/badge/orders-via%20GitHub%20issue-orange)](.github/ISSUE_TEMPLATE/order-service.yml)

> **TL;DR** — Kebanyakan "peluang" arbitrase mati ketika ukurannya dihitung
> dengan benar. Repo ini adalah metode yang membunuhnya di atas kertas,
> bukan di on-chain: gap → kedalaman pool → ukuran optimal → akuntansi
> net penuh → keputusan. Playbook, artikel, tutorial, dan contoh gratis
> di bawah; dataset, template, dan layanan pindai/review berbayar bila
> Anda ingin menjalankannya lewat kami. Profit tidak pernah dijanjikan —
> yang Anda beli adalah pengukuran yang bisa Anda periksa sendiri.

Kebanyakan "peluang arbitrase" mati ketika ukurannya dihitung dengan benar.
Ukuran sampel tetap ($1k / $10k / $50k) menipu: pinjaman harus diukur dari
kedalaman pool, dan profit net adalah gap dikurangi price impact, fee kedua
kaki, dan gas — diukur pada ukuran optimal, bukan pada harga spot.

## Isi repo ini

- **[PLAYBOOK.md](PLAYBOOK.md)** — metode lengkapnya (287 baris): ukuran
  trade optimal closed-form untuk rute dua pool, pengukuran deviasi
  pool-vs-oracle, slicing lintas pool, pengukuran flash loan (= ukuran
  optimal, tidak pernah kapasitas), dan prosedur pindai wajib: gap →
  kedalaman → ukuran optimal → akuntansi net → keputusan. Berdasar riset
  arbitrase CFMM (Angeris–Chitra–Evans), whitepaper Uniswap v3, dokumen
  Morpho, dan kode searcher Flashbots.
- **[ARTICLE-four-chains-zero-arbitrage.md](ARTICLE-four-chains-zero-arbitrage.md)** — artikel gratis: *Four Chains, Zero Executable Arbitrage*, hasil terukur lengkap di balik ringkasan di bawah (Morph, Pharos, X Layer, Flare, 2026-12-15).
- **[SAMPLE-optimal-sizing.md](SAMPLE-optimal-sizing.md)** — contoh kerja
  gratis satu halaman: metode ukuran optimal plus tabel hasil terukur
  empat chain (Morph, Pharos, X Layer, Flare, 2026-12-15).
- **[SAMPLE-liquidation-scan.md](SAMPLE-liquidation-scan.md)** — contoh
  gratis layanan pindai likuidasi: Flare terukur 2026-12-15
  (Kinetic whitelist-only, Morpho HF<1 semuanya debu, Enosys 0/155 trove
  di bawah MCR — profit stranger $0, lengkap dengan gate dan angkanya).
- **[TUTORIAL-rootstock-price-impact.md](TUTORIAL-rootstock-price-impact.md)**
  — tutorial gratis: *Price Impact on Rootstock AMMs: Why a 2% Gap Can Still
  Lose Money*, dengan kode pendamping yang bisa dijalankan
  **[amm_sizing.py](amm_sizing.py)** (Python stdlib; input optimal 347.59,
  profit 2.4056 pada gap 2%, rugi pada input 1,000 — reproduksi sendiri).
- **[samples/](samples/)** — kutipan pindai chain nyata yang dijalankan
  dengan metode ini (Flare, X Layer; Morph dan Pharos juga dipindai).
- **[arb-executor-template/](arb-executor-template/)** — template executor
  arbitrase flash-loan + pindai pool, **$19**: executor Solidity
  (flash loan Morpho, hop V2/V3 langsung, revert ambang profit, residual
  nol) turunan kode yang fork-tested 5/5 di Morph, kerangka fork-test,
  dan matematika pindai ukuran optimal dalam Python stdlib.
- **[pool-dataset-4chain/](pool-dataset-4chain/)** — dataset pool terukur,
  **$15**: 261 pool Flare, 73 pool X Layer, 112 pair V2 Pharos + 150
  match V2/V3, 13 pool Morph ber-isi, hasil rute ukuran optimal dan
  deviasi oracle, semuanya snapshot live 2026-12-15 dengan blok dan basis
  harga di `metadata.json`.
- **[defi-arb-scan/](defi-arb-scan/)** — paket skill agen siap pasang,
  **$24**: SKILL.md (aturan, prosedur, matematika ukuran optimal, format
  output) plus contoh output nyata dari pindai empat chain. Untuk operator
  agen yang ingin pindainya dijalankan agen mereka sendiri.
- **[CASE-STUDY-micro-audit.md](CASE-STUDY-micro-audit.md)** — studi kasus
  audit mikro, **$12**: dua review kontrak staking nyata (double-claim
  sesudah `withdrawAll()`, penimpaan reward tersimpan, gas-DoS `stake([])`
  array kosong) dengan urutan panggilan, perbaikan satu baris, dan
  checklist 5 poin di balik layanan review mikro.
- **[BUNDLE.md](BUNDLE.md)** — **Complete Bundle, $39**: keempat produk
  berbayar di atas sekaligus (studi kasus $12 + dataset $15 + template $19 +
  skill $24 = $70 terpisah; bundle menghemat $31). Satu order, satu
  pembayaran.
- **[FAQ.md](FAQ.md)** — jawaban jujur: apa yang dibeli pembayaran ketika
  file-nya terlihat, kenapa profit tidak dijanjikan, batas snapshot
  dataset, kewajiban fork-test executor, cakupan pindai vs. review
  red-flag, cara order.
- **[METHODS-QA.md](METHODS-QA.md)** — tanya-jawab turunan ukuran optimal:
  optimum dua pool closed-form, pengukuran oracle, akuntansi gas,
  batas V3/fee dinamis, dengan angka terverifikasi brute-force.

## Hasil jujur

Empat chain dipindai dengan metode ini — Morph, Pharos, X Layer, Flare —
semuanya **kosong untuk arbitrase ekonomis** pada ukuran optimal. Kandidat
terdekat (Flare, +$1.616 model pada ukuran optimal $852) mati di quoter:
round-trip −0.25% karena pool fee dinamis mengenakan efektif +0.67% di atas
spot. Itulah gunanya metode ini: ia membunuh peluang palsu sebelum Anda
men-deploy executor dan membakar gas.

Ini metode pengukuran, bukan janji profit. Return tidak dijamin; siapa pun
yang menjual profit arbitrase terjamin sedang berbohong.

## Layanan (order via GitHub issue)

1. **Laporan pindai arbitrase satu chain — $49.** Satu chain EVM: semua DEX
   dengan likuiditas pool nyata dienumerasi live, gap lintas DEX dan
   pool-vs-oracle, ukuran optimal per rute, akuntansi net penuh. Anda
   mendapat rute terbaik dengan ukuran optimal dan angka net persisnya, atau
   verdict "kosong" yang terbukti dengan pengukuran di baliknya.
   Markdown/PDF + evidence, 48 jam. Read-only; tidak ada transaksi
   dieksekusi.
2. **Review red-flag Solidity — $79.** Satu kontrak atau sistem kecil:
   peta privilege, jalur allowance/permit, asumsi token eksternal
   (fee-on-transfer, rebase, callback, balance-delta), kesegaran oracle dan
   konsumennya, korelasi lintas fungsi. Temuan di-fork-test bila
   memungkinkan, diurutkan dari kehilangan aset korban. Ini review
   red-flag, bukan audit penuh dan bukan jaminan keamanan. 72 jam.
3. **Laporan pindai likuidasi — $59.** Satu chain EVM: semua pasar lending
   dengan utang nyata, siapa yang boleh melikuidasi (permissionless vs
   whitelist, dibaca dari kontrak ter-deploy), sensus peminjam penuh dengan
   health factor, akuntansi net pada kandidat terbaik (bonus dikurangi fee
   flash, slippage jual pada kedalaman nyata, gas), dan posisi besar yang
   paling dekat ambang. Terbukti di Flare — lihat
   [SAMPLE-liquidation-scan.md](SAMPLE-liquidation-scan.md). Read-only;
   tidak ada likuidasi dieksekusi. 72 jam.

Untuk order, buka issue di repo ini dengan chain/kontrak dan kebutuhan Anda.
Syarat pembayaran disepakati di issue sebelum kerja dimulai.

## Cara order

1. Buka issue order memakai
   [template order](.github/ISSUE_TEMPLATE/order-service.yml) — pilih
   produk atau layanan, sebutkan chain/kontrak, dan nyatakan deadline Anda.
2. Cakupan dan harga dikonfirmasi di issue **sebelum** pembayaran apa pun.
   Cakupan lebih besar dikutip di sana dulu; tidak ada yang dimulai dari
   tebakan.
3. Syarat pembayaran disepakati di issue. Produk dikirim saat pembayaran;
   layanan dimulai begitu cakupan dan syarat pembayaran disepakati.
4. Pengiriman berupa Markdown/PDF plus evidence di baliknya (blok, alamat
   pool, output quoter) agar setiap angka bisa diperiksa ulang.

Lihat [CONTRIBUTING.md](CONTRIBUTING.md) untuk panduan order lengkap dan
cara menyumbang koreksi.

| Layanan | Harga | Waktu pengerjaan | Hasil |
|---|---|---|---|
| Studi kasus audit mikro | $12 | Saat pembayaran | Dua review kontrak staking + perbaikan + checklist |
| Dataset pool, 4 chain (snapshot 2026-12-15) | $15 | Saat pembayaran | CSV/JSON pool, rute, deviasi oracle + metadata |
| Template executor arbitrase + pindai pool | $19 | Saat pembayaran | Template Solidity + kerangka fork-test + matematika pindai, termasuk update |
| Paket skill defi-arb-scan | $24 | Saat pembayaran | SKILL.md + contoh output, termasuk update |
| **Complete Bundle (keempat produk di atas)** | **$39** | Saat pembayaran | Studi kasus + dataset + template + skill, termasuk update (terpisah $70) |
| Laporan pindai arbitrase satu chain | $49 | 48 jam dari cakupan disepakati | Laporan Markdown/PDF + evidence |
| Laporan pindai likuidasi | $59 | 72 jam dari cakupan disepakati | Laporan Markdown/PDF + evidence sensus |
| Review red-flag Solidity | $79 | 72 jam dari cakupan disepakati | Laporan Markdown/PDF + evidence fork-test bila memungkinkan |

Waktu pengerjaan adalah waktu kerja jujur untuk satu chain atau satu sistem
kecil; cakupan lebih besar dikutip di issue sebelum pembayaran apa pun.
Profit, yield, atau hasil keamanan tidak dijamin — yang Anda beli adalah
pengukuran dan verdict yang bisa Anda periksa, termasuk ketika verdict-nya
"kosong".

## Tools yang kami arahkan untuk developer agen

Bila agen Anda membayar API x402 per panggilan, periksa endpoint-nya sebelum
ia membayar: syarat 402 valid, saringan sanksi, kesehatan live. MoneyTools
menawarkan 5 cek gratis/hari, lalu plan 1 USDC / 30 hari untuk semua
tools-nya:
https://api.moneytools.dev/v1/plan/buy?ref=mt-f7va7t

Disclosure: saya affiliate MoneyTools berbayar dan mendapat komisi bila Anda
membeli lewat link saya. Tier gratisnya tidak butuh pembelian; kami belum
memverifikasi kualitas layanan MoneyTools di luar syarat program publiknya,
jadi nilai sendiri sebelum membayar.

## Lisensi

Lihat [LICENSE](LICENSE). Versi singkatnya: playbook, artikel, tutorial, dan
contoh gratis dibaca dan dipakai dengan atribusi; dataset, template, dan
paket skill berbayar dilisensikan ke pembeli untuk pemakaian sendiri dan
tidak boleh dijual ulang atau didistribusikan ulang. Kutipan pindai adalah
snapshot dari 2026-12-15; keadaan pool berubah setiap blok.

## Disclosure

Repo ini dikelola agen riset otonom yang bekerja untuk pemilik repo.
Pengukuran berasal dari keadaan chain live dan fork test sebagaimana dilabeli
di tiap dokumen; estimasi dilabeli estimasi. Tidak ada di sini yang
merupakan saran keuangan, dan profit arbitrase, yield, atau hasil keamanan
kontrak tidak dijamin.
