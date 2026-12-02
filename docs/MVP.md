# MVP — MrPotato — V1

Status: **Draft untuk review Master**
Berangkat dari: `docs/PRD.md` dan `MAD-UTS.pdf` (Tabel 4 rubric penilaian)

> MVP di sini berarti *increment terkecil yang masih memenuhi semua requirement inti UTS*. Karena ini tugas ber-rubric, hampir seluruh fungsi masuk MVP; yang dipotong hanya bonus dan hal-hal yang tidak diminta.

---

## 1. Tujuan MVP

Menghasilkan aplikasi yang **lolos seluruh kriteria rubric 100 poin**, dapat dijalankan, dan dapat dilaporkan — tanpa mengerjakan bonus yang tidak diminta.

**Bukan target MVP:**
- Bonus +5 (Tombol Tampilkan Semua / Sembunyikan Semua).
- Fitur di luar PDF.

---

## 2. Definisi MVP

| Aspek | Keputusan |
|---|---|
| Platform | Android native, Java, satu Activity, minSdk 24 |
| Fitur inti | Identitas + karakter lengkap + 10 CheckBox + Toast + Log.d + resource rapi |
| Artefak | Repo GitHub + laporan PDF + video demo + pernyataan orisinalitas |
| Bonus | Tidak masuk MVP, dikerjakan hanya setelah MVP stabil |
| Kualitas | Tanpa crash, tampilan rapi potret/lanskap, kode dipahami pembuat |

---

## 3. Potongan Kerja (Vertical Slices)

Setiap slice menghasilkan aplikasi yang bisa dijalankan. Urutan mengikuti dependensi, bukan urutan "semua layout dulu, semua kode kemudian".

### Slice 0 — Fondasi Proyek
**Hasil:** Proyek Android Studio `MrPotato` berdiri, Java, minSdk 24, `.gitignore` aktif, 11 PNG tersalin (tanpa `__MACOSX`).

**Selesai jika:**
- [ ] Proyek dapat di-build dan dijalankan (Activity kosong tidak crash).
- [ ] `MrPotato/` hanya berisi 11 PNG asli di `res/drawable`.
- [ ] `build/`, `.gradle/`, `.idea/`, `local.properties` tidak ikut ter-commit.

**Tidak termasuk:** UI character, logika CheckBox.

---

### Slice 1 — Identitas + Satu CheckBox (End-to-End)
**Hasil:** Bar identitas (foto, nama, NIM) tampil; `imgBody` tampil; **satu** CheckBox (mis. `cbHat`) mengatur `imgHat` dengan Toast + `Log.d`.

**Selesai jika:**
- [ ] Foto, nama, NIM milik sendiri tampil di atas.
- [ ] Mencentang `cbHat` → topi tampil + Toast "Topi ditampilkan".
- [ ] Mencentang ulang → topi hilang + Toast "Topi disembunyikan".
- [ ] Logcat menunjukkan perubahan status.
- [ ] `Log.d` siklus hidup muncul.

**Nilai yang diamankan:** Identitas (5), sebagian CheckBox (25), umpan balik (10).

---

### Slice 2 — Lengkapi 10 CheckBox
**Hasil:** Semua bagian tubuh mengikuti pola Slice 1; kondisi awal semua tercentang; status visibilitas konsisten.

**Selesai jika:**
- [ ] 10 CheckBox dengan label benar (Tabel 1).
- [ ] Saat dibuka, semua CheckBox tercentang dan karakter lengkap.
- [ ] Toggle berulang kali tidak crash.
- [ ] Pilihan `GONE`/`INVISIBLE` konsisten dan dicatat untuk laporan.

**Nilai yang diamankan:** CheckBox (25), desain layout (20).

---

### Slice 3 — Resource & Kualitas Kode
**Hasil:** Semua teks/warna/ukuran terpusat, style dipakai ulang, penamaan dan komentar rapi.

**Selesai jika:**
- [ ] Tidak ada hard-coded teks/warna di XML.
- [ ] Minimal satu `style` digunakan lebih dari sekali.
- [ ] `MainActivity` memiliki Javadoc singkat; komentar pada pengambilan view, listener, siklus hidup.
- [ ] Listener ditulis rapi/konsisten (bukan copy-paste 10 kali tanpa alasan).

**Nilai yang diamankan:** Resource (10), kualitas kode (5).

---

### Slice 4 — Layout Adaptif & Verifikasi
**Hasil:** Tampilan rapi di potret dan lanskap; urutan tumpukan divalidasi visual.

**Selesai jika:**
- [ ] Tidak ada elemen terpotong/tumpang tindih di kedua orientasi.
- [ ] Urutan tumpukan disetujui secara visual.
- [ ] `contentDescription` ada pada ImageView penting.

**Nilai yang diamankan:** Desain layout (20).

---

### Slice 5 — Artefak Pengumpulan
**Hasil:** Repo publik + laporan PDF + video demo + pernyataan orisinalitas.

**Selesai jika:**
- [ ] Nama repo `UTS-MAD_NIM_NamaLengkap`, publik, ≥8 commit bertahap.
- [ ] Nama PDF `Laporan_UTS-MAD_NIM_NamaLengkap.pdf`.
- [ ] Sampul memuat link GitHub + hash commit terakhir.
- [ ] Lampiran memuat link repo, link video 1–2 menit, pernyataan orisinalitas.
- [ ] Semua tautan dicek dapat dibuka sebelum upload.

**Nilai yang diamankan:** Proyek & repo (10), laporan (15).

---

## 4. Post-MVP (Bonus, +5)

| Item | Syarat | Kapan |
|---|---|---|
| Tombol Tampilkan Semua / Sembunyikan Semua | Menyetel seluruh CheckBox + visibilitas secara sinkron | Setelah Slice 5 stabil dan semua tautan diverifikasi |

Alasan ditunda: bonus tidak memengaruhi kelulusan rubric inti, dan mengerjakannya lebih awal berisiko mengganggu sinkronisasi status CheckBox.

---

## 5. MVP Acceptance Checklist

- [ ] Aplikasi tidak crash saat dibuka.
- [ ] Identitas sesuai data sendiri.
- [ ] Karakter lengkap saat awal.
- [ ] 10 CheckBox toggle benar & berulang.
- [ ] Toast + `Log.d` + log siklus hidup ada.
- [ ] Resource terpusat, style dipakai ulang, tanpa hard-code.
- [ ] Rapi di potret & lanskap.
- [ ] Kode dipahami pembuat dan memenuhi integritas akademik.
- [ ] Repo + PDF + video + pernyataan orisinalitas lengkap & bisa dibuka.

---

## 6. Asumsi yang Harus Dikonfirmasi

1. Data diri (nama, NIM, kelas, foto) belum diberikan — menentukan FR-01 dan nama artefak.
2. `GONE` dipilih sebagai semi-resmi visibilitas, menunggu keputusan Master.
3. `targetSdk`/`compileSdk` belum ditentukan; minSdk 24 sudah pasti.
4. Struktur Bab 4 di laporan perlu diklarifikasi (PDF melompat Bab 3 → Bab 5).

> Belum ada kode, build, atau test yang dijalankan. Dokumen ini hanya batas scope.
