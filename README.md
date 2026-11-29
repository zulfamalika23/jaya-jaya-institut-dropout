# Proyek Akhir: Menyelesaikan Permasalahan Institusi Pendidikan

## Business Understanding

Jaya Jaya Institut merupakan institusi pendidikan perguruan yang telah berdiri sejak tahun 2000. Meskipun memiliki reputasi baik dengan banyak lulusan berkualitas, institusi ini menghadapi masalah tingginya angka *dropout* siswa. Tingkat dropout yang tinggi berdampak negatif terhadap reputasi institusi dan efisiensi sumber daya pendidikan.

### Permasalahan Bisnis

1. Tingginya angka *dropout* siswa menjadi ancaman serius bagi keberlangsungan dan reputasi institusi.
2. Belum adanya sistem deteksi dini (*early warning system*) untuk mengidentifikasi siswa yang berisiko dropout sehingga intervensi dapat dilakukan lebih awal.
3. Kurangnya pemahaman terhadap faktor-faktor utama yang memengaruhi keputusan siswa untuk dropout.

### Cakupan Proyek

1. Melakukan analisis data eksploratif (EDA) untuk memahami karakteristik siswa yang dropout vs graduate.
2. Membangun model machine learning untuk memprediksi siswa yang berpotensi dropout.
3. Membuat business dashboard untuk monitoring performa siswa.
4. Membangun prototype sistem prediksi dropout menggunakan Streamlit.
5. Memberikan rekomendasi action items berdasarkan hasil analisis.

### Persiapan

Sumber data: [Dataset Students' Performance — Dicoding](https://github.com/dicodingacademy/dicoding_dataset/blob/main/students_performance/data.csv)

Setup environment:
```
python -m venv venv
source venv/bin/activate  # Untuk Linux/Mac
# venv\Scripts\activate   # Untuk Windows
pip install -r requirements.txt
```

## Business Dashboard

Dashboard monitoring performa siswa Jaya Jaya Institut menampilkan:

- **Distribusi Status Siswa**: proporsi Graduate, Dropout, dan Enrolled.
- **Pengaruh Scholarship**: perbandingan dropout rate antara penerima dan non-penerima beasiswa.
- **Faktor Finansial**: pengaruh status pembayaran tuition terhadap dropout.
- **Performa Akademik**: rata-rata nilai semester 1 dan 2 per status siswa.
- **Distribusi Usia**: pola usia pendaftaran berdasarkan status.
- **Top Course dengan Dropout Terbanyak**: program studi yang perlu perhatian khusus.

Dashboard dapat diakses secara online melalui tautan berikut:

[https://zulfamalika23.github.io/jaya-jaya-institut-dropout/dashboard.html](https://zulfamalika23.github.io/jaya-jaya-institut-dropout/dashboard.html)

Screenshot dashboard juga tersedia di file `zulfamalika23-dashboard.png`.

## Menjalankan Sistem Machine Learning

Prototype sistem machine learning dibangun menggunakan **Streamlit** dan di-deploy ke **Streamlit Community Cloud**.

Untuk menjalankan secara lokal:
```
streamlit run app.py
```

Link Streamlit Cloud: [https://zulfamalika23-jaya-jaya-institut-dropout-app-06kdoj.streamlit.app/](https://zulfamalika23-jaya-jaya-institut-dropout-app-06kdoj.streamlit.app/)

## Conclusion

Berdasarkan analisis yang telah dilakukan, diperoleh beberapa kesimpulan:

1. **Tingkat dropout**: Dari total 3.630 siswa (yang sudah memiliki status akhir), sebanyak 1.421 siswa (39,1%) mengalami dropout dan 2.209 siswa (60,9%) berhasil lulus.

2. **Faktor akademik adalah prediktor utama**: Jumlah mata kuliah yang disetujui (*approved*) dan nilai rata-rata (*grade*) di semester 1 dan 2 merupakan fitur terpenting dalam memprediksi dropout. Siswa dengan jumlah approved rendah memiliki risiko dropout yang jauh lebih tinggi.

3. **Faktor finansial berpengaruh signifikan**: Siswa yang menunggak pembayaran tuition (Tuition_fees_up_to_date = 0) memiliki tingkat dropout yang jauh lebih tinggi dibandingkan yang pembayarannya lancar.

4. **Beasiswa membantu retensi**: Penerima beasiswa (Scholarship_holder = 1) memiliki tingkat dropout yang lebih rendah, menunjukkan bahwa dukungan finansial berperan penting.

5. **Model Gradient Boosting** mencapai akurasi 93,1% dalam memprediksi dropout, dengan recall 91% untuk kelas dropout — cukup baik untuk sistem deteksi dini.

### Rekomendasi Action Items

Berdasarkan hasil analisis, berikut rekomendasi yang dapat dilakukan Jaya Jaya Institut:

- **Implementasi Early Warning System**: Deploy model machine learning yang telah dibuat untuk memantau siswa secara real-time. Siswa dengan probabilitas dropout > 70% harus segera ditandai untuk mendapat perhatian khusus.

- **Program Bimbingan Akademik Intensif**: Fokuskan bimbingan pada siswa yang memiliki jumlah mata kuliah approved rendah di semester pertama. Sediakan tutor tambahan dan sesi remedial untuk meningkatkan performa akademik mereka.

- **Perluas Program Beasiswa**: Data menunjukkan penerima beasiswa memiliki retensi lebih tinggi. Pertimbangkan untuk memperluas cakupan beasiswa, terutama bagi siswa dari latar belakang ekonomi kurang mampu yang menunjukkan potensi akademik.

- **Sistem Monitoring Pembayaran**: Buat notifikasi dini untuk siswa yang mulai menunggak pembayaran tuition. Tawarkan opsi cicilan atau bantuan finansial sebelum masalah membesar.

- **Evaluasi Program Studi**: Identifikasi program studi (*course*) dengan dropout rate tertinggi dan lakukan evaluasi kurikulum, metode pengajaran, serta beban studi pada program tersebut.
