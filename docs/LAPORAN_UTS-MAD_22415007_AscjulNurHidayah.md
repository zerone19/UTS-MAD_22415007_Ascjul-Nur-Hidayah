# LAPORAN UJIAN TENGAH SEMESTER
## Mobile Application Development
### Aplikasi MrPotato

---

**Nama:** Ascjul Nur Hidayah
**NIM:** 22415007
**Kelas:** [isi kelas]
**Mata Kuliah:** Mobile Application Development
**Dosen:** Muhammad Avied Bachmid, S.Kom., M.Kom.
**Tahun:** 2026

**Link Repositori GitHub:** [isi link repo]
**Hash Commit Terakhir:** [isi hash commit]
**Link Video Demo:** [isi link video]

<div style="page-break-after: always;"></div>

---

## Bab 1. Pendahuluan dan Analisis Konsep Mobile

### 1.1 Deskripsi Aplikasi dan Masalah yang Diselesaikan

MrPotato adalah aplikasi Android native berbasis Java yang menampilkan karakter Mr. Potato hasil penyusunan sebelas gambar PNG. Setiap bagian tubuh selain badan dapat ditampilkan atau disembunyikan melalui CheckBox, sehingga pengguna dapat mengubah tampilan karakter secara langsung. Di bagian atas layar ditampilkan identitas pembuat berupa foto profil, nama lengkap, dan NIM.

Masalah yang diselesaikan adalah kebutuhan akan contoh aplikasi sederhana yang melatih penguasaan komponen dasar Android: penyusunan hierarki view, pengelolaan resource, penanganan event CheckBox, pengaturan visibilitas, serta pemberian umpan balik melalui Toast dan Logcat. Aplikasi ini tidak memerlukan database, jaringan, maupun library pihak ketiga.

### 1.2 Daftar Komponen View dan Alasan Pemilihannya

| Komponen | Jumlah | Alasan |
|---|---|---|
| `LinearLayout` | 3 | Menyusun elemen secara berurutan; root horizontal sesuai ketentuan, sedangkan kolom identitas dan kolom karakter/CheckBox bersifat vertikal. |
| `FrameLayout` | 1 | Menumpuk sebelas `ImageView` pada satu titik sehingga membentuk satu karakter utuh. |
| `ImageView` | 11 | Menampilkan badan dan sepuluh bagian tubuh dari aset PNG. |
| `TextView` | 2 | Menampilkan nama lengkap dan NIM. |
| `CheckBox` | 10 | Mengatur tampil/sembunyi setiap bagian tubuh. |
| `ScrollView` | 1 | Menjaga panel CheckBox tetap dapat digulir pada layar pendek atau mode lanskap. |

Pemilihan komponen disesuaikan dengan kebutuhan minimal pada Tabel 2 PDF: `LinearLayout` horizontal untuk root, nested `LinearLayout` untuk identitas, dan `FrameLayout` untuk karakter.

### 1.3 Perbandingan Pendekatan Pengembangan

| Pendekatan | Kelebihan | Kekurangan | Kesesuaian |
|---|---|---|---|
| Native (Java/Kotlin) | Performa terbaik, akses penuh API, ukuran aplikasi relatif kecil | Khusus satu platform | **Dipilih** karena tugas menetapkan Java native |
| Hybrid (WebView) | Cepat dikembangkan dengan HTML/CSS/JS | Performa dan integrasi API terbatas | Tidak sesuai ketentuan |
| Cross-platform (Flutter/React Native) | Satu basis kode untuk banyak platform | Menambah runtime dan dependensi | Tidak diperlukan |
| Web app | Mudah diakses lewat browser | Bukan aplikasi Android native, tanpa akses penuh perangkat | Tidak sesuai |

Project ini dibuat dengan pendekatan **native Java** karena PDF secara eksplisit menetapkan proyek Android Studio berbahasa Java dengan satu `MainActivity`, sehingga pendekatan lain justru menyimpang dari ketentuan.

### 1.4 Ekosistem Android yang Ditargetkan

- **minSdk 24 (Android 7.0 Nougat):** ditetapkan PDF. API 24 dipilih agar aplikasi tetap dapat berjalan pada perangkat lama namun masih mendukung komponen yang digunakan.
- **compileSdk dan targetSdk 36:** mengikuti platform SDK yang terpasang pada lingkungan pengembangan. Penggunaan targetSdk terbaru mengurangi mode kompatibilitas dan memastikan perilaku aplikasi sesuai versi Android modern.
- **Bahasa Java** dengan `AppCompatActivity` dari AndroidX AppCompat agar tema dan kompatibilitas lintas versi terjaga.

### 1.5 Tema Warna dan Struktur Layout

Tema warna menggunakan palet biru sebagai warna primer (`#1976D2`), biru gelap (`#1565C0`) untuk status bar, dan kuning (`#FFC107`) sebagai aksen. Warna didefinisikan terpusat di `colors.xml` dan diterapkan melalui `themes.xml`, sehingga tidak ada warna hard-coded di layout.

Struktur layout menggunakan root `LinearLayout` horizontal dengan `weightSum` 10. Kolom identitas diberi bobot 3, sedangkan kolom karakter dan CheckBox diberi bobot 7. Kolom kanan dibagi lagi secara vertikal: `FrameLayout` untuk karakter (bobot 1) dan `ScrollView` berisi sepuluh CheckBox (bobot 1). Pembagian ini menjaga tampilan tetap rapi pada orientasi potret maupun lanskap.

---

<div style="page-break-before: always;"></div>

## Bab 2. Perancangan Layout

### 2.1 Wireframe

**Orientasi potret**

```
+-------------------------------------+
|              MrPotato               |  <- ActionBar
+--------------+----------------------+
|  [Foto]      |                      |
|  Nama        |      Karakter        |
|  NIM         |      MrPotato        |
|              |      (FrameLayout)   |
|              +----------------------+
|              | [x] Tangan           |
|              | [x] Telinga          |
|              | [x] Mata             |
|              | [x] Alis             |
|              | [x] Kacamata         |
|              | [x] Topi             |
|              | [x] Mulut            |
|              | [x] Kumis            |
|              | [x] Hidung           |
|              | [x] Sepatu           |
+--------------+----------------------+
```

**Orientasi lanskap**

```
+-------------------------------------------------------+
|                      MrPotato                         |
+--------------+--------------------+-------------------+
|  [Foto]      |                    | [x] Tangan        |
|  Nama        |   Karakter         | [x] Telinga       |
|  NIM         |   MrPotato         | [x] Mata          |
|              |                    | [x] Alis          |
|              |                    | [x] Kacamata      |
|              |                    | [x] Topi          |
|              |                    | [x] Mulut         |
|              |                    | [x] Kumis         |
|              |                    | [x] Hidung        |
|              |                    | [x] Sepatu        |
+--------------+--------------------+-------------------+
```

### 2.2 Hierarki View (View Tree)

```
LinearLayout (root, horizontal, weightSum=10)
|-- LinearLayout (identitas, vertical, weight=3, gravity=center_horizontal)
|   |-- ImageView  @+id/imgProfil
|   |-- TextView   @+id/tvNama
|   `-- TextView   @+id/tvNim
`-- LinearLayout (vertical, weight=7)
    |-- FrameLayout @+id/frameMrPotato (weight=1)
    |   |-- ImageView @+id/imgBody
    |   |-- ImageView @+id/imgArms
    |   |-- ImageView @+id/imgEars
    |   |-- ImageView @+id/imgShoes
    |   |-- ImageView @+id/imgHat
    |   |-- ImageView @+id/imgEyes
    |   |-- ImageView @+id/imgEyebrows
    |   |-- ImageView @+id/imgGlasses
    |   |-- ImageView @+id/imgNose
    |   |-- ImageView @+id/imgMustache
    |   `-- ImageView @+id/imgMouth
    `-- ScrollView (weight=1)
        `-- LinearLayout (vertical)
            |-- CheckBox @+id/cbArms
            |-- CheckBox @+id/cbEars
            |-- CheckBox @+id/cbEyes
            |-- CheckBox @+id/cbEyebrows
            |-- CheckBox @+id/cbGlasses
            |-- CheckBox @+id/cbHat
            |-- CheckBox @+id/cbMouth
            |-- CheckBox @+id/cbMustache
            |-- CheckBox @+id/cbNose
            `-- CheckBox @+id/cbShoes
```

### 2.3 Tabel Pemetaan Bagian Tubuh

| No | Bagian Tubuh | File Aset | ImageView | CheckBox | Teks Toast |
|---|---|---|---|---|---|
| 1 | Badan | `body.png` | `imgBody` | - | - |
| 2 | Tangan | `arms.png` | `imgArms` | `cbArms` | Tangan ditampilkan / disembunyikan |
| 3 | Telinga | `ears.png` | `imgEars` | `cbEars` | Telinga ditampilkan / disembunyikan |
| 4 | Mata | `eyes.png` | `imgEyes` | `cbEyes` | Mata ditampilkan / disembunyikan |
| 5 | Alis | `eyebrows.png` | `imgEyebrows` | `cbEyebrows` | Alis ditampilkan / disembunyikan |
| 6 | Kacamata | `glasses.png` | `imgGlasses` | `cbGlasses` | Kacamata ditampilkan / disembunyikan |
| 7 | Topi | `hat.png` | `imgHat` | `cbHat` | Topi ditampilkan / disembunyikan |
| 8 | Mulut | `mouth.png` | `imgMouth` | `cbMouth` | Mulut ditampilkan / disembunyikan |
| 9 | Kumis | `mustache.png` | `imgMustache` | `cbMustache` | Kumis ditampilkan / disembunyikan |
| 10 | Hidung | `nose.png` | `imgNose` | `cbNose` | Hidung ditampilkan / disembunyikan |
| 11 | Sepatu | `shoes.png` | `imgShoes` | `cbShoes` | Sepatu ditampilkan / disembunyikan |

### 2.4 Urutan Tumpukan Gambar

Urutan dari belakang ke depan:

```
body -> arms -> ears -> shoes -> hat -> eyes -> eyebrows -> glasses -> nose -> mustache -> mouth
```

Alasan: badan menjadi dasar siluet; tangan, telinga, dan sepatu berada dekat badan; topi berada di atas badan; elemen wajah (mata, alis, kacamata, hidung, kumis, mulut) diletakkan paling depan agar tetap terbaca dan tidak tertutup bagian lain. Seluruh PNG memiliki kanvas yang sama (367x428 px) sehingga dapat ditumpuk tanpa mengubah ukuran file.

---

<div style="page-break-before: always;"></div>

## Bab 3. Implementasi

### 3.1 Struktur Proyek

```
MrPotato/
|-- app/
|   |-- build.gradle
|   `-- src/main/
|       |-- AndroidManifest.xml
|       |-- java/com/ascjul/mrpotato/MainActivity.java
|       `-- res/
|           |-- drawable/   (11 PNG + foto profil)
|           |-- layout/activity_main.xml
|           `-- values/     (strings.xml, colors.xml, dimens.xml, themes.xml, styles.xml)
|-- build.gradle
|-- settings.gradle
|-- gradle.properties
`-- gradlew / gradlew.bat
```

### 3.2 Resource

Semua teks disimpan di `strings.xml`, warna di `colors.xml`, ukuran di `dimens.xml`, dan minimal satu style dipakai ulang. Contoh `dimens.xml`:

```xml
<dimen name="margin_small">8dp</dimen>
<dimen name="margin_medium">16dp</dimen>
<dimen name="photo_size">80dp</dimen>
<dimen name="text_name">18sp</dimen>
<dimen name="text_nim">14sp</dimen>
<dimen name="text_checkbox">16sp</dimen>
```

Style `PartCheckBox` dipakai oleh kesepuluh CheckBox:

```xml
<style name="PartCheckBox">
    <item name="android:layout_width">match_parent</item>
    <item name="android:layout_height">wrap_content</item>
    <item name="android:minWidth">48dp</item>
    <item name="android:minHeight">48dp</item>
    <item name="android:gravity">center_vertical</item>
    <item name="android:textSize">@dimen/text_checkbox</item>
</style>
```

Dengan cara ini tidak ada teks, warna, atau ukuran yang ditulis langsung di layout.

### 3.3 Pengambilan Referensi View

```java
private void bindViews() {
    tvNama = findViewById(R.id.tvNama);
    tvNim = findViewById(R.id.tvNim);

    imgArms = findViewById(R.id.imgArms);
    // ... (ImageView lainnya)

    cbArms = findViewById(R.id.cbArms);
    // ... (CheckBox lainnya)
}
```

Penjelasan: `findViewById` menghubungkan objek Java dengan view yang didefinisikan di `activity_main.xml`. Referensi disimpan sebagai field agar dapat dipakai ulang oleh listener tanpa mencari view berulang kali.

### 3.4 Listener CheckBox

```java
private void bindToggle(CheckBox checkBox, ImageView imageView, String namaBagian) {
    checkBox.setOnCheckedChangeListener(new CompoundButton.OnCheckedChangeListener() {
        @Override
        public void onCheckedChanged(CompoundButton buttonView, boolean isChecked) {
            imageView.setVisibility(isChecked ? View.VISIBLE : View.GONE);
            String pesan = namaBagian + (isChecked ? " ditampilkan" : " disembunyikan");
            Toast.makeText(MainActivity.this, pesan, Toast.LENGTH_SHORT).show();
            Log.d(TAG, pesan);
        }
    });
}
```

Penjelasan: setiap CheckBox memakai `setOnCheckedChangeListener`. Helper `bindToggle` dipanggil sepuluh kali dengan pasangan CheckBox dan ImageView yang berbeda, sehingga kode tidak berulang tanpa alasan dan tetap mudah dibaca. Parameter `namaBagian` berasal dari `strings.xml` melalui `getString(...)`.

### 3.5 Pengaturan Visibilitas

```java
imageView.setVisibility(isChecked ? View.VISIBLE : View.GONE);
```

Project ini memilih **`GONE`** ketika bagian tubuh disembunyikan. Alasannya: pada `FrameLayout` hasil visual `GONE` sama dengan `INVISIBLE`, tetapi `GONE` juga mengeluarkan view dari perhitungan layout dan hit-testing. Karena semua gambar ditumpuk pada satu titik, tidak ada pergeseran posisi bagian lain saat salah satu gambar disembunyikan.

### 3.6 Toast dan Log.d

```java
Toast.makeText(MainActivity.this, pesan, Toast.LENGTH_SHORT).show();
Log.d(TAG, pesan);
```

Toast memberi umpan balik singkat kepada pengguna, misalnya "Topi disembunyikan". `Log.d` mencatat perubahan yang sama ke Logcat dengan tag `MrPotato`, sehingga proses dapat diverifikasi saat pengujian.

### 3.7 Log Siklus Hidup Activity

```java
@Override
protected void onCreate(Bundle savedInstanceState) {
    super.onCreate(savedInstanceState);
    setContentView(R.layout.activity_main);
    Log.d(TAG, "onCreate");
    // ...
}

@Override
protected void onStart() {
    super.onStart();
    Log.d(TAG, "onStart");
}

@Override
protected void onResume() {
    super.onResume();
    Log.d(TAG, "onResume");
}

@Override
protected void onPause() {
    super.onPause();
    Log.d(TAG, "onPause");
}

@Override
protected void onStop() {
    super.onStop();
    Log.d(TAG, "onStop");
}

@Override
protected void onDestroy() {
    super.onDestroy();
    Log.d(TAG, "onDestroy");
}
```

Penjelasan: log pada setiap metode siklus hidup memudahkan pemantauan urutan `onCreate -> onStart -> onResume -> onPause -> onStop -> onDestroy` saat aplikasi dibuka, dipindah ke background, diputar, atau ditutup.

### 3.8 Alur Kerja Satu CheckBox

Contoh `cbHat`:

1. Saat `onCreate`, `setInitialState()` memanggil `cbHat.setChecked(true)` sehingga topi tampil.
2. Listener dipasang melalui `bindToggle(cbHat, imgHat, "Topi")`.
3. Pengguna menghapus centang `cbHat`.
4. `onCheckedChanged` menerima `isChecked = false`.
5. `imgHat.setVisibility(View.GONE)` menyembunyikan topi.
6. Toast "Topi disembunyikan" muncul dan `Log.d` mencatatnya.
7. Saat dicentang kembali, `isChecked = true`, `imgHat` kembali `VISIBLE`, dan Toast "Topi ditampilkan" muncul.

### 3.9 Pengujian

| Uji | Langkah | Hasil yang Diharapkan |
|---|---|---|
| Kondisi awal | Buka aplikasi | Semua CheckBox tercentang, karakter lengkap |
| Sembunyikan | Hapus centang salah satu CheckBox | Bagian hilang, Toast muncul, Logcat mencatat |
| Tampilkan | Centang kembali | Bagian muncul, Toast muncul |
| Berulang | Toggle 5x per bagian | Tidak crash, status konsisten |
| Rotasi | Putar layar potret / lanskap | Layout tidak terpotong, status tetap |
| Siklus hidup | Tekan Home lalu buka lagi | Logcat menampilkan onPause/onStop/onStart/onResume |

> Lampiran screenshot Logcat dan aplikasi ditambahkan sebelum pengumpulan.

---

<div style="page-break-before: always;"></div>

## Bab 5. Penutup

### 5.1 Kesimpulan

Aplikasi MrPotato berhasil dibangun sebagai aplikasi Android native Java satu Activity. Karakter disusun dari sebelas PNG di dalam `FrameLayout`, dan sepuluh CheckBox mengatur tampil/sembunyi setiap bagian tubuh menggunakan `setVisibility`. Setiap perubahan memberikan umpan balik melalui Toast dan `Log.d`, sedangkan siklus hidup Activity tercatat di Logcat. Seluruh teks, warna, dan ukuran dikelola melalui resource, dan layout tetap rapi pada orientasi potret maupun lanskap.

### 5.2 Kendala yang Dihadapi

- Menentukan urutan tumpukan gambar agar wajah tidak tertutup bagian lain.
- Menjaga panel CheckBox tetap terlihat pada layar lanskap yang pendek, sehingga digunakan `ScrollView`.
- Menyesuaikan konfigurasi Gradle dan SDK dengan lingkungan Android Studio yang tersedia.
- Memastikan touch target CheckBox memenuhi ukuran minimum 48dp.

### 5.3 Refleksi Pembelajaran

Melalui project ini saya memahami bahwa aplikasi Android sederhana pun menuntut perencanaan hierarki view yang baik. Saya belajar menghubungkan layout XML dengan kode Java, mengelola event CheckBox, memilih `GONE`/`INVISIBLE`, serta memanfaatkan Toast dan Logcat untuk memverifikasi perilaku aplikasi. Saya juga belajar bahwa penggunaan resource terpusat membuat kode lebih rapi dan mudah diubah.

---

<div style="page-break-before: always;"></div>

## Daftar Pustaka

1. Android Developers. *App resources overview*. https://developer.android.com/guide/topics/resources
2. Android Developers. *Layouts*. https://developer.android.com/develop/ui/views/layout/declaring-layout
3. Android Developers. *Create a UI with layouts*. https://developer.android.com/develop/ui/views/layout
4. Android Developers. *The activity lifecycle*. https://developer.android.com/guide/components/activities/activity-lifecycle
5. Android Developers. *Toast*. https://developer.android.com/guide/topics/ui/notifiers/toasts
6. Android Developers. *Logging*. https://developer.android.com/reference/android/util/Log
7. Materi kuliah Mobile Application Development, pertemuan 1-7.

---

<div style="page-break-before: always;"></div>

## Lampiran

### A. Link Repositori GitHub

[isi link repo publik `UTS-MAD_22415007_AscjulNurHidayah`]

### B. Link Video Demo

[isi link video screen record 1-2 menit]

### C. Pernyataan Orisinalitas

Saya yang bertanda tangan di bawah ini, nama: **Ascjul Nur Hidayah**, NIM: **22415007**, menyatakan bahwa project UTS Pengembangan Aplikasi Perangkat Mobile ini adalah hasil karya saya sendiri. Sumber rujukan dan bantuan alat telah saya cantumkan. Saya bersedia menerima sanksi akademik apabila pernyataan ini tidak benar.

Kendari, ______________ 2026
Tanda tangan: ______________________
