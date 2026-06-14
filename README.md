# Mini Project 2 - Object Counting (Hitung Jumlah Mobil)

**Nama:** Bintang Narindra Putra Pratama  
**NRP:** 5024231038  
**Mata Kuliah:** Pengolahan Citra dan Video  

---

## 1. Jumlah Mobil Terdeteksi
Berdasarkan eksekusi program `counting.py` pada citra `input/parking_ori.jpg`, jumlah mobil yang berhasil terdeteksi oleh sistem adalah **28 mobil**. 

Berdasarkan perhitungan manual menggunakan visualisasi mata, terdapat total 29 mobil pada gambar. Perbedaan hasil perhitungan akan dijelaskan dibawah.

---

## 2. Penjelasan Pipeline
Pendekatan yang digunakan dalam proyek ini adalah pendekatan **Hybrid (Color-space + Thresholding + Morphology + Connected Components)** yang menduplikat persis alur kerja pengolahan citra pada gambar acuan tugas.

Berikut adalah langkah-langkah *pipeline* beserta alasannya:
1. **Value Channel Extraction (HSV):** Alih-alih menggunakan Grayscale konvensional, citra dikonversi ke ruang warna HSV dan diambil komponen *Value* (kecerahan). Hal ini mempermudah pemisahan objek berdasarkan intensitas cahaya tanpa terpengaruh oleh variasi warna asli cat mobil (merah, biru, putih).
2. **Gaussian Blur:** Diaplikasikan dengan kernel $(5 \times 5)$ untuk menghaluskan tekstur kasar pada permukaan aspal jalanan agar tidak terbaca sebagai *noise tepi*.
3. **Top-Hat Morphology:** Menggunakan `cv2.MORPH_TOPHAT` dengan kernel besar $(21 \times 21)$. Operasi ini sangat krusial untuk mengekstrak objek-objek terang (mobil) yang berada di atas latar belakang yang cenderung gelap (aspal), sekaligus mereduksi dampak pencahayaan makro yang tidak merata.
4. **Otsu Thresholding:** Mengonversi hasil Top-Hat menjadi citra biner secara otomatis berdasarkan penyebaran histogram piksel.
5. **Morphological Opening & Closing:** - *Opening* dengan kernel $(3 \times 3)$ untuk menghapus *noise* garis-garis tipis marka parkir.
   - *Closing* dengan kernel $(7 \times 7)$ sebanyak 2 iterasi untuk menutup rongga kosong di dalam bodi mobil (seperti kaca depan yang gelap atau bayangan kap mesin) agar objek tetap utuh.
6. **Connected Components + Filtering:** Menggunakan `cv2.connectedComponentsWithStats` untuk mendeteksi *blob* objek tunggal. Hasil komponen kemudian disaring secara ketat berdasarkan geometri mobil nyata: Rentang Luas (*Area*) antara **800 hingga 90.000 piksel** dan *Aspect Ratio* (lebar/tinggi) antara **0.35 hingga 3.5**.

---

## 3. Visualisasi Tahapan
Setelah program dijalankan, semua file visualisasi langkah pemrosesan terisolasi akan disimpan secara otomatis di dalam folder `output/steps/`:
* `1_original.png` — Citra masukan awal.
* `2_value_channel.png` — Hasil ekstraksi kecerahan ruang warna HSV.
* `3_blurred.png` — Citra setelah reduksi noise aspal.
* `4_top_hat.png` — Hasil isolasi objek terang via transformasi Top-Hat.
* `5_morphology.png` — Hasil akhir citra biner pasca operasi *opening* dan *closing*.
* `../result.png` — Hasil akhir utama berupa *bounding box* hijau dan nomor indeks mobil.

Selain file terpisah, program juga menghasilkan visualisasi terpadu berupa **Kisi Grid 2x3 (Tampilan Matplotlib)** yang disimpan dengan nama `output/result_visual.png`.

---

## 4. Analisis & Kendala
* **Kelebihan Pipeline:** Penerapan metode *Top-Hat* terbukti sangat efektif untuk mengisolasi mobil putih dan berwarna terang dari permukaan aspal. Penggunaan batas bawah area yang diturunkan hingga `800` juga membantu mendeteksi mobil-mobil kecil yang sebelumnya terabaikan.
* **Kendala Utama (Penyebab Selisih Hitung):** 
1. *Low Contrast pada Mobil Gelap:* Mobil yang berwarna hitam atau abu-abu tua memiliki nilai *Value* yang sangat dekat dengan warna aspal. Saat proses *thresholding*, bodi mobil gelap ini tidak membentuk kontur utuh (malah menyatu dengan jalanan) sehingga gagal lolos seleksi area minimum.
2. *Fragmentasi Objek (Double Count/Noise):* Beberapa mobil memiliki kaca film atau bayangan internal yang terlalu pekat, membuat satu mobil terpecah menjadi 2-3 komponen biner kecil terpisah saat *thresholding*. Komponen kecil ini akhirnya gugur saat difilter karena areanya di bawah `800` piksel.
* **Perbaikan:** Untuk mendeteksi sisa mobil gelap secara akurat tanpa *deep learning*, diperlukan ekstraksi berbasis *Edge Detection* lokal (seperti Canny atau Sobel) yang dikombinasikan dengan algoritma *Watershed* untuk memisahkan bodi mobil dari marka parkir secara independen.

---

## 5. Cara Menjalankan Program
1. Pastikan struktur repositori Anda sudah sesuai ketentuan:
   ```text
   mp2-object-counting/
   ├── counting.py
   └── input/
       └── parking_ori.jpg
   
2. Buka terminal, masuk ke direktori utama proyek, lalu jalankan perintah:
   ```Bash
   py counting.py

## 6. Dokumentasi
| Tahap | Gambar |
|--------|--------|
| Original | ![](documentation/ori.png) |
| Value Channel | ![](documentation/gray.png) |
| Gaussian Blur | ![](documentation/blur.png) |
| Top Hat | ![](documentation/top-hat.png) |
| Morphology | ![](documentation/morph.png) |
| Result | ![](output/result.png) |
