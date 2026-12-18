# YT Kids Purba — Produksi Video Cerita Hewan Purbakala untuk Anak

Gunakan skill ini untuk membuat video YouTube (Shorts vertikal dan video
horizontal) berisi cerita animasi hewan purbakala berbahasa Indonesia
untuk anak, proyek Joe + Omega. Proyek ada di
`~/workspace/projects/yt-kids-purba/` — baca `README.md` di sana untuk
workflow lengkap dan `RISET.md` (bila ada) untuk tren/kata kunci.

## Format konten

Tiga format, template naskah lengkap di
`~/workspace/projects/yt-kids-purba/templates/naskah.md`:

1. **Shorts kuis** (vertikal 1080×1920, ±30–45 dtk): hook pertanyaan →
   petunjuk → jeda berpikir → jawaban + fakta → penutup.
2. **Cerita tenang** (horizontal 1920×1080, ±3–6 mnt): sapaan + ajakan
   anteng → tokoh → kejadian lembut diselingi fakta → penutup menenangkan.
3. **Shorts berhitung** (vertikal, ±30–50 dtk): hitung 1–5 dengan
   `teks_besar` per angka → total + fakta → penutup.

Setiap naskah wajib punya: **hook 2 detik** (pertanyaan/sapaan penasaran),
**fakta** akurat yang disederhanakan, **ajakan anteng** (duduk nyaman,
bernapas, mengamati bersama), dan **CTA aman anak** (mengajak penasaran /
menonton lagi — bukan menyuruh klik, subscribe, komentar, atau berbagi).

## Aturan keamanan anak (tidak bisa ditawar)

- Tanpa kekerasan grafis atau menakutkan: tidak ada adegan memangsa,
  darah, hewan ketakutan/mati, suara kaget/teriakan, musik menghentak.
  Hewan pemangsa dibahas dari ciri tubuh/kebiasaannya saja.
- Fakta akurat dan sederhana: nama, jenis makanan, perbandingan ukuran
  yang masuk akal, zaman hidup. Ragu = sederhanakan atau jangan klaim.
- Bahasa Indonesia sederhana, kalimat pendek, satu ide per adegan.
  Caption maks ±6 kata; angka di narasi ditulis sebagai kata ("tiga").
- Konten **made for kids**: saat upload (manual oleh Joe di YouTube
  Studio) ditandai "dibuat untuk anak-anak". Jangan menjanjikan komentar/
  notifikasi/fitur interaktif di dalam video atau deskripsi.
- Upload selalu manual oleh Joe. Skill ini menyiapkan file video +
  usulan judul/deskripsi/thumbnail; jangan mengunggah apa pun sendiri.

## Batasan media

- Semua aset buatan sendiri atau bebas hak cipta yang jelas: visual
  dibuat sendiri, musik latar disintesis pipeline (sine ffmpeg), narasi
  TTS. Jangan mengambil musik/gambar/video dari internet tanpa lisensi
  jelas. `yt-dlp` (di venv proyek) hanya untuk riset metadata publik,
  bukan mengunduh konten orang untuk dipakai ulang.
- TTS utama: `/opt/hatch/bin/tts speak --language id` (lihat skill
  spoken-audio). Cadangan: `edge-tts` di venv proyek, suara
  `id-ID-GadisNeural` / `id-ID-ArdiNeural`.

## Workflow & perintah pipeline

1. Ide + format → 2. naskah dari template → 3. gambar per adegan →
4. config JSON → 5. rakit → 6. thumbnail → 7. judul/deskripsi →
8. serahkan ke Joe untuk upload manual.

```bash
cd ~/workspace/projects/yt-kids-purba

# Video baru: salin contoh config, isi adegan, taruh gambar di assets/
mkdir -p produksi/<slug>/assets
python3 pipeline/rakit.py --contoh > produksi/<slug>/config.json

# Rakit (path di config relatif terhadap folder config)
python3 pipeline/rakit.py produksi/<slug>/config.json
python3 pipeline/rakit.py produksi/<slug>/config.json \
    --output produksi/<slug>/hasil.mp4 --format horizontal

# Thumbnail dari frame video horizontal
ffmpeg -ss 5 -i produksi/<slug>/hasil.mp4 -frames:v 1 \
    produksi/<slug>/thumbnail.jpg
```

Config per adegan: `gambar` (wajib), `caption`, `teks_besar` (angka
raksasa tengah, untuk berhitung), narasi salah satu dari `teks_narasi`
(disintesis TTS otomatis, di-cache di `.cache-narasi/`) / `narasi` (file
audio) / `durasi` (tanpa narasi), `gerak`
(`zoom_masuk|zoom_keluar|pan_kanan|pan_kiri|pan_atas|pan_bawah|diam`),
`jeda_setelah`, `kecepatan_narasi` (bawaan 95; cerita tenang 88–92).
Level atas: `format` (`vertikal`|`horizontal`), `output`, `fps`,
`musik: {aktif, volume}` (bawaan volume 0.12 di bawah narasi),
`normalisasi` (loudnorm -16 LUFS). Detail: `pipeline/contoh-config.json`
dan README proyek.

Hasil rakit: mp4 H.264/AAC, Ken Burns pan/zoom, caption bakar DejaVu Sans
Bold besar dengan kotak semi-transparan, musik latar lembut buatan
sendiri (`pipeline/musik.py`, progresi sine C–Am–F–G).

## Pemeriksaan sebelum serah ke Joe

- `ffprobe` hasil: resolusi sesuai format, ada stream audio+video,
  durasi masuk akal (Shorts < 60 dtk idealnya ±30–50 dtk).
- Tonton/dengarkan awal dan akhir: hook jelas di 2 detik pertama, narasi
  terbaca benar (nama hewan!), musik tidak menutupi suara, caption tidak
  tertutup UI Shorts (pipeline sudah memberi margin bawah).
- Cek ulang fakta dan aturan keamanan anak di atas pada naskah final.
