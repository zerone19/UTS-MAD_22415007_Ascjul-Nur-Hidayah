# MrPotato — Aplikasi Android Native (UTS Mobile Application Development)

Aplikasi Android native berbasis Java yang menampilkan karakter Mr. Potato dari 11 aset gambar PNG bertumpuk di dalam `FrameLayout`. Pengguna dapat menampilkan dan menyembunyikan 10 bagian tubuh melalui `CheckBox` secara interaktif dengan umpan balik `Toast` dan `Logcat`.

---

## Identitas Mahasiswa

- **Nama:** Ascjul Nur Hidayah
- **NIM:** 22415007
- **Mata Kuliah:** Mobile Application Development
- **Dosen Pengampu:** Muhammad Avied Bachmid, S.Kom., M.Kom.
- **Repositori:** [https://github.com/zerone19/UTS-MAD_22415007_Ascjul-Nur-Hidayah](https://github.com/zerone19/UTS-MAD_22415007_Ascjul-Nur-Hidayah)

---

## Unduh APK

APK siap pasang (debug-signed) tersedia di direktori [`releases/`](releases/):

- **File APK:** [`releases/MrPotato-v1.0-debug.apk`](releases/MrPotato-v1.0-debug.apk)
- **Tautan unduh langsung:** [Download MrPotato-v1.0-debug.apk](https://github.com/zerone19/UTS-MAD_22415007_Ascjul-Nur-Hidayah/raw/main/releases/MrPotato-v1.0-debug.apk)

### Cara Instal di Perangkat Android
1. Unduh file `MrPotato-v1.0-debug.apk`.
2. Buka file APK pada perangkat Android (minimal Android 7.0 / API 24).
3. Izinkan instalasi dari sumber tidak dikenal (*Install unknown apps*) jika diminta, lalu pilih **Install**.

---

## Fitur Utama

- **Identitas Pembuat:** Menampilkan Nama (`Ascjul Nur Hidayah`) dan NIM (`22415007`) secara horizontal lurus di bawah ActionBar/navbar.
- **Karakter Bertumpuk (`FrameLayout`):** Menggabungkan 11 aset PNG (`body`, `arms`, `ears`, `shoes`, `hat`, `eyes`, `eyebrows`, `glasses`, `nose`, `mustache`, `mouth`). Bagian badan (`imgBody`) selalu tampil.
- **10 `CheckBox` Interaktif (2 Kolom):**
  - Kolom kiri: Tangan (`cbArms`), Telinga (`cbEars`), Mata (`cbEyes`), Alis (`cbEyebrows`), Kacamata (`cbGlasses`).
  - Kolom kanan: Topi (`cbHat`), Mulut (`cbMouth`), Kumis (`cbMustache`), Hidung (`cbNose`), Sepatu (`cbShoes`).
- **Kondisi Awal Lengkap:** Saat aplikasi dibuka (`onCreate`), seluruh `CheckBox` tercentang dan karakter tampil utuh.
- **Umpan Balik & Siklus Hidup:** Setiap toggle `CheckBox` mengubah visibilitas (`View.VISIBLE` / `View.GONE`), menampilkan `Toast`, dan mencatat `Log.d` dengan tag `MrPotato`. Siklus hidup `Activity` (`onCreate`, `onStart`, `onResume`, `onPause`, `onStop`, `onDestroy`) juga dicatat ke Logcat.

---

## Spesifikasi Teknis

| Komponen | Nilai |
|---|---|
| Package / Application ID | `com.ascjul.mrpotato` |
| Bahasa | Java (Java 21) |
| Minimum SDK | API 24 (Android 7.0 Nougat) |
| Compile & Target SDK | API 36 |
| Android Gradle Plugin | `8.13.0` |
| Gradle Wrapper | `8.14.5` |
| Dependensi | `androidx.appcompat:appcompat:1.7.0` |

---

## Struktur Proyek

```text
.
├── app/
│   ├── build.gradle
│   └── src/main/
│       ├── AndroidManifest.xml
│       ├── java/com/ascjul/mrpotato/
│       │   └── MainActivity.java
│       └── res/
│           ├── drawable/           # 11 gambar PNG bagian tubuh Mr. Potato
│           ├── layout/
│           │   └── activity_main.xml
│           └── values/
│               ├── colors.xml
│               ├── dimens.xml
│               ├── strings.xml
│               ├── styles.xml
│               └── themes.xml
├── docs/                           # Dokumen perencanaan & laporan UTS
├── releases/
│   └── MrPotato-v1.0-debug.apk     # APK hasil build
├── build.gradle
├── gradle.properties
├── settings.gradle
├── gradlew / gradlew.bat
└── README.md
```

---

## Cara Build dari Source Code

Pastikan Android SDK (API 36) dan JDK 21 sudah terkonfigurasi:

```bash
# Windows
.\gradlew.bat assembleDebug

# macOS / Linux
./gradlew assembleDebug
```

Hasil build APK akan tersedia di `app/build/outputs/apk/debug/app-debug.apk`.
