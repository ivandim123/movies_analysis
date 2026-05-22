# Laporan Proyek Machine Learning - Muhammad Ivan Dimitra

## Project Overview

### Latar Belakang
Dalam era digital saat ini, pengguna seringkali dihadapkan pada pilihan yang sangat banyak, termasuk dalam memilih film yang ingin ditonton. Dengan ribuan film tersedia di berbagai platform, pengguna membutuhkan bantuan untuk menemukan film yang sesuai dengan preferensi mereka. Sistem rekomendasi hadir untuk menjawab permasalahan ini dengan menyaring dan merekomendasikan konten berdasarkan preferensi pengguna. Salah satu metode sistem rekomendasi yang umum digunakan adalah Content-Based Filtering, yang memberikan rekomendasi berdasarkan kemiripan konten, seperti genre, sinopsis, atau elemen lain dari film yang disukai pengguna sebelumnya.

### Pentingnya Proyek Ini
Penerapan sistem rekomendasi berbasis konten memungkinkan platform film untuk meningkatkan pengalaman pengguna (user experience) dengan menawarkan pilihan film yang lebih relevan. Selain itu, sistem rekomendasi dapat membantu meningkatkan retensi pengguna dan waktu interaksi dalam aplikasi atau platform penyedia layanan film. Mengembangkan sistem rekomendasi yang efektif juga penting dalam dunia nyata untuk meningkatkan daya saing layanan streaming seperti Netflix, Disney+, dan Amazon Prime.

### Riset dan Referensi
Beberapa penelitian menunjukkan pentingnya sistem rekomendasi dalam industri hiburan:

- [Recommender Systems. Communications of the ACM](https://doi.org/10.1145/245108.245121)
Hasil: Menunjukkan bahwa sistem rekomendasi dapat secara signifikan meningkatkan pengalaman pengguna dengan membantu mereka menemukan item yang relevan, terutama dalam lingkungan digital dengan informasi berlimpah. Penelitian ini juga menekankan pentingnya personalisasi dalam layanan daring seperti toko buku dan penyedia film.  
- [Content-based recommender systems: State of the art and trends](https://www.semanticscholar.org/paper/Content-based-Recommender-Systems%3A-State-of-the-Art-Lops-Degemmis/ffdefb57372320d25f7e6a692cc7aee9b9da3354)
Hasil: Menunjukkan bahwa content-based filtering efektif untuk memberikan rekomendasi yang sesuai dengan preferensi individu berdasarkan deskripsi konten. Mereka juga menunjukkan bahwa teknik ini sangat berguna saat data pengguna masih terbatas (cold-start), dan lebih mudah dijelaskan dibanding metode berbasis kolaboratif.  

## Business Understanding

### Problem Statements
- **Pengguna kesulitan menemukan film yang sesuai dengan preferensi mereka**  
Banyaknya pilihan film membuat pengguna merasa kewalahan saat harus memilih film yang sesuai dengan selera pribadi mereka, tanpa adanya bantuan sistem rekomendasi yang tepat.

- **Rekomendasi film yang ditampilkan sering kali tidak relevan**  
Sistem rekomendasi yang kurang akurat dapat menampilkan film yang tidak sesuai dengan preferensi pengguna, sehingga mengurangi kepuasan dan loyalitas pengguna terhadap platform.

### Goals
- **Menyediakan sistem rekomendasi film yang personal dan sesuai preferensi pengguna**  
Sistem rekomendasi dirancang untuk menganalisis preferensi pengguna berdasarkan konten film atau pola perilaku pengguna agar dapat menyarankan film yang relevan.

- **Meningkatkan relevansi dan akurasi rekomendasi film yang ditampilkan kepada pengguna**  
Dengan algoritma yang tepat, sistem mampu mengenali pola kesukaan pengguna sehingga dapat menyarankan film yang lebih sesuai, meningkatkan waktu interaksi dan retensi pengguna.

### Solution Statements
- **Content-Based Filtering**  
Sistem menganalisis fitur dari film (seperti genre, sinopsis, bahasa, dll.) yang disukai pengguna dan merekomendasikan film lain dengan karakteristik serupa. Pendekatan ini sangat cocok untuk pengguna baru atau ketika informasi pengguna lain tidak tersedia.

- **Collaborative Filtering**  
Sistem mencari kemiripan antar pengguna berdasarkan pola rating dan preferensi. Film yang disukai oleh pengguna lain yang mirip akan direkomendasikan. Pendekatan ini efektif untuk menemukan rekomendasi yang mungkin tidak terdeteksi dengan pendekatan berbasis konten saja.

## Data Understanding

## Data Understanding

Pada proyek ini digunakan tiga dataset utama dari [The Movies Dataset](https://www.kaggle.com/datasets/rounakbanik/the-movies-dataset), yaitu: `movies_metadata.csv`, `ratings.csv`, dan `links.csv`. Dataset ini berasal dari situs GroupLens dan berisi data film beserta rating yang diberikan oleh pengguna.

### 1. Movies Metadata

- **Jumlah data**: 45.466 baris dan 24 kolom.
- **Kondisi data**:
  - **Missing value**: Terdapat 105.562 nilai kosong yang tersebar di berbagai kolom.
  - **Duplikasi**: Ditemukan 17 baris duplikat.

- **Deskripsi fitur**:
  - `adult`: Apakah film mengandung konten dewasa.
  - `belongs_to_collection`: Koleksi film (jika film bagian dari seri).
  - `budget`: Anggaran produksi film.
  - `genres`: Genre film dalam bentuk daftar.
  - `homepage`: URL halaman resmi film.
  - `id`: ID unik film.
  - `imdb_id`: ID film pada situs IMDb.
  - `original_language`: Bahasa asli film.
  - `original_title`: Judul asli film.
  - `overview`: Ringkasan cerita atau sinopsis film.
  - `popularity`: Skor popularitas berdasarkan metrik TMDB.
  - `poster_path`: Path menuju poster film.
  - `production_companies`: Perusahaan produksi.
  - `production_countries`: Negara tempat produksi.
  - `release_date`: Tanggal rilis film.
  - `revenue`: Pendapatan film.
  - `runtime`: Durasi film dalam menit.
  - `spoken_languages`: Bahasa yang digunakan dalam film.
  - `status`: Status film (misal: Released, Post Production).
  - `tagline`: Slogan promosi film.
  - `title`: Judul film.
  - `video`: Apakah film merupakan video.
  - `vote_average`: Rata-rata rating dari pengguna TMDB.
  - `vote_count`: Jumlah total suara dari pengguna TMDB.

### 2. Ratings

- **Jumlah data**: 26.024.289 baris dan 4 kolom.
- **Kondisi data**:
  - **Missing value**: Tidak ada nilai kosong.
  - **Duplikasi**: Tidak ditemukan duplikasi.
- **Deskripsi fitur**:
  - `userId`: ID pengguna.
  - `movieId`: ID film.
  - `rating`: Nilai rating (skala 1–5).
  - `timestamp`: Waktu rating diberikan (format UNIX timestamp).

### 3. Links

- **Jumlah data**: 45.843 baris dan 3 kolom.
- **Kondisi data**:
  - **Missing value**: Kolom `tmdbId` memiliki 219 nilai kosong.
  - **Duplikasi**: Tidak ditemukan duplikasi.
- **Deskripsi fitur**:
  - `movieId`: ID film (menghubungkan ke dataset `ratings.csv`).
  - `imdbId`: ID film pada IMDb.
  - `tmdbId`: ID film pada The Movie Database (TMDB).


![Genre Before Explode](genre_1.png)
- Terlihat ada kejanggalan karena ada value yang kosong padahal sudah dibersihkan dengan dropna, sepertinya ini efek dictionary format dari fitur tersebut sehingga perlu dipecah dan dihapus data yang kosong.
![Language](language.png)
- Terlihat distribusi data hanya terpusat pada satu kategori saja yaitu en. Hal ini dapat menciptakan bias ketika model dilatih sehingga saya tidak menggunakan fitur ini untuk pelatihan model.
![Rating](count_rating.png)
- Terlihat cukup banyak user yang memberikan rating untuk setiap film, walau distribusi tidak merata namun setiap kategori memiliki cukup banyak pemberian rating. Jadi data ini sudah bagus.
![Genre After Explode](genre_2.png)
- Setelah dipecah, terlihat distribusi yang lebih jelas dari setiap genre. Hal ini juga disebabkan oleh pemisahan setiap genre menjadi satu komponen per film. Terkadang satu film dapat memiliki lebih dari 1 genre. Namun, pada kasus visualisasi ini, kita membuat semua genre terpisah namun tetap diperhitungkan semua genre dalam satu film tanpa membuang genre atau mengambil genre utama saja. Untuk distribusinya tidak merata, namun setidaknya tidak terpusat pada satu kategori saja. Jadi menurut saya, data ini sudah baik.

## Data Preparation

## Content-Based Filtering

### 1. Pemilihan Fitur dan Pembersihan Awal
**Kode**:
```python
movies_select = movies[['title', 'overview', 'genres', 'original_language']]
movies_select = movies_select.drop_duplicates()
movies_select = movies_select.dropna()
```

**Alasan**:
- **Pemilihan Fitur**: Fitur `title`, `overview`, `genres`, dan `original_language` dipilih karena merepresentasikan karakteristik utama film. `title` untuk identifikasi, `overview` untuk ringkasan cerita, `genres` untuk kategori tematik, dan `original_language` untuk konteks budaya/bahasa yang relevan dengan preferensi pengguna.
- **Menghapus Duplikat**: Data duplikat dapat mengganggu perhitungan kemiripan (misalnya, film yang muncul berkali-kali akan tampak lebih relevan). Menghapus duplikat memastikan setiap film hanya muncul sekali, menjaga integritas data.
- **Menghapus Nilai Kosong (NA)**: Nilai kosong pada fitur penting seperti `overview` atau `genres` akan menghambat pemrosesan teks atau perhitungan kemiripan. Menghapus NA memastikan semua film memiliki data lengkap untuk vektorisasi TF-IDF.

---

### 2. Preprocessing Kolom `genres`
**Kode**:
```python
import ast

def parse_genres(genre_str):
    try:
        genres = ast.literal_eval(genre_str)
        if isinstance(genres, list) and len(genres) > 0:
            return [g['name'] for g in genres]
        else:
            return None
    except:
        return None

movies_select['genres_parsed'] = movies_select['genres'].apply(parse_genres)
movies_select = movies_select.dropna(subset=['genres_parsed'])
```

**Alasan**:
- **Mengubah String Dictionary ke List**: Kolom `genres` awalnya berupa string dictionary (misalnya, `"[{'id': 28, 'name': 'Action'}]"`). Mengubahnya menjadi list nama genre (misalnya, `['Action', 'Adventure']`) memungkinkan penggunaan untuk pemrosesan teks dan penggabungan dengan fitur lain seperti `overview`.
- **Menangani Genre Invalid atau Kosong**: Logika `try-except` dan pengembalian `None` untuk genre kosong/invalid mencegah error saat parsing, memastikan ketahanan terhadap data yang bermasalah.
- **Menghapus Genre Kosong**: Film tanpa genre (setelah parsing) tidak memiliki informasi konten yang cukup untuk rekomendasi berbasis konten. Menghapusnya memastikan hanya film dengan data genre yang bermakna yang digunakan.

---

### 3. Pembuatan Fitur Gabungan
**Kode**:
```python
movies_select['genres_str'] = movies_select['genres_parsed'].apply(lambda x: ' '.join(x))
movies_select['combined_text'] = movies_select['overview'] + ' ' + movies_select['genres_str']
```

**Alasan**:
- **Menggabungkan Genre ke String**: Mengubah list genre (misalnya, `['Action', 'Adventure']`) menjadi string tunggal (misalnya, `"Action Adventure"`) memungkinkan genre diperlakukan sebagai bagian dari input teks untuk vektorisasi TF-IDF, sehingga berkontribusi pada profil konten film.
- **Menggabungkan `overview` dan `genres_str`**: Menggabungkan ringkasan cerita (`overview`) dengan informasi genre menciptakan representasi teks yang komprehensif untuk setiap film. Teks gabungan ini mencakup narasi dan tema kategori, memungkinkan perbandingan kemiripan antar film yang lebih akurat.

---

### 4. Vektorisasi dengan TF-IDF
**Kode**:
```python
from sklearn.feature_extraction.text import TfidfVectorizer

tfidf = TfidfVectorizer(stop_words='english')
tfidf_matrix = tfidf.fit_transform(movies_select['combined_text'])
```

**Alasan**:
- **Vektorisasi TF-IDF**: Mengubah `combined_text` menjadi matriks TF-IDF mengonversi data teks menjadi format numerik yang sesuai untuk machine learning. TF-IDF memberi bobot pada kata berdasarkan kepentingannya (frekuensi di deskripsi film relatif terhadap seluruh dataset), memungkinkan perhitungan kemiripan (misalnya, cosine similarity).
- **Menghapus Stop Words**: Kata umum dalam bahasa Inggris (misalnya, “the”, “is”) tidak memiliki nilai semantik yang signifikan dan dapat menimbulkan noise. Menghapusnya memastikan matriks TF-IDF fokus pada istilah yang bermakna, meningkatkan kualitas rekomendasi.
- **Membuat Matriks Sparse**: Matriks `tfidf_matrix` merepresentasikan data teks berdimensi tinggi secara efisien, memungkinkan perhitungan kemiripan film yang skalabel untuk rekomendasi berbasis konten.

---

## Collaborative Filtering

### 1. Penggabungan Dataset
**Kode**:
```python
link['imdb_id'] = link['imdbId'].apply(lambda x: f'tt{int(x):07d}')
ratings_links = pd.merge(rating, link[['movieId', 'imdb_id']], on='movieId', how='left')
merged_data = pd.merge(ratings_links, movies[['imdb_id', 'title']], on='imdb_id', how='left')
```

**Alasan**:
- **Memformat `imdb_id`**: Mengubah `imdbId` ke format standar (misalnya, `tt1234567`) memastikan konsistensi saat menggabungkan dengan dataset `movies` yang menggunakan `imdb_id`, mencegah kegagalan penggabungan karena perbedaan format.
- **Menggabungkan `ratings` dengan `links`**: Dataset `ratings` hanya memiliki `movieId`, tanpa judul film. Menggabungkan dengan `links` melalui `movieId` menambahkan `imdb_id`, memungkinkan keterkaitan dengan dataset `movies`.
- **Menggabungkan dengan `movies`**: Menambahkan `title` dari dataset `movies` melalui `imdb_id` membuat data lebih mudah dibaca dan digunakan untuk rekomendasi, karena pengguna mengharapkan judul film dalam hasil. Penggabungan `left` mempertahankan semua rating, meskipun beberapa film tidak memiliki metadata.

---

### 2. Pemilihan Fitur dan Pembersihan
**Kode**:
```python
colla_fil = merged_data[['title', 'userId', 'movieId', 'rating']]
colla_fil = colla_fil.drop_duplicates()
colla_fil = colla_fil.dropna()
```

**Alasan**:
- **Pemilihan Fitur**: Fitur `title`, `userId`, `movieId`, dan `rating` penting untuk collaborative filtering. `userId` mengidentifikasi pengguna, `movieId` mengidentifikasi film, `rating` mengukur preferensi pengguna, dan `title` memberikan identifikasi yang ramah pengguna untuk rekomendasi.
- **Menghapus Duplikat**: Entri user-film-rating yang duplikat dapat mendistorsi model dengan melebih-lebihkan interaksi tertentu. Menghapus duplikat memastikan setiap rating unik, menjaga akurasi data.
- **Menghapus Nilai Kosong**: Nilai kosong pada `title`, `userId`, `movieId`, atau `rating` akan menghambat pemrosesan oleh algoritma collaborative filtering (misalnya, Surprise). Menghapus NA memastikan dataset lengkap dan dapat digunakan.

---

### 3. Format untuk Library `Surprise`
**Kode**:
```python
from surprise import Dataset, Reader

reader = Reader(rating_scale=(0.5, 5))
data_surprise = Dataset.load_from_df(colla_fil[['userId', 'movieId', 'rating']], reader)
```

**Alasan**:
- **Menyesuaikan Format Input Surprise**: Library Surprise memerlukan struktur data khusus dengan kolom `userId`, `movieId`, dan `rating`. Memilih hanya kolom ini memastikan kompatibilitas dengan algoritma Surprise (misalnya, SVD, KNN).
- **Menentukan Skala Rating**: Menentukan `rating_scale=(0.5, 5)` memberi tahu model tentang rentang rating yang valid, memastikan normalisasi dan interpretasi yang tepat selama pelatihan dan evaluasi.
- **Memuat ke Dataset**: Mengonversi DataFrame menjadi objek `Dataset` Surprise memungkinkan penggunaan fungsi bawaan Surprise, seperti pemisahan data dan pelatihan model, yang dioptimalkan untuk collaborative filtering.

---

### 4. Split Data
**Kode**:
```python
from surprise.model_selection import train_test_split
trainset, testset = train_test_split(data_surprise, test_size=0.2)
```

**Alasan**:
- **Pemisahan Data Train-Test**: Membagi data menjadi set pelatihan (80%) dan pengujian (20%) memungkinkan model belajar dari satu bagian dan dievaluasi pada bagian lain, memberikan estimasi performa yang tidak bias (misalnya, RMSE, MAE) pada data yang belum dilihat.
- **Evaluasi Realistis**: Pemisahan data secara acak mensimulasikan skenario dunia nyata di mana model harus memprediksi rating untuk interaksi user-film baru, memastikan evaluasi mencerminkan kebutuhan rekomendasi praktis.
- **Dukungan untuk Metode Alternatif**: Menyebutkan metode seperti Leave-One-Out (meski tidak digunakan di sini) menunjukkan fleksibilitas. Pemisahan train-test lebih sederhana dan cepat dibandingkan Leave-One-Out, cocok untuk dataset besar sambil tetap memberikan evaluasi yang kuat.


## Modeling
### Content-Based Filtering
- Algoritma: Menggunakan cosine similarity antar vektor TF-IDF sebagai dasar untuk mengukur kemiripan antar film.
- Output: Rekomendasi top-N film yang mirip dengan film yang sudah disukai user.
- top-N recommendation: Dengan kode get_recommendations("The Godfather") didapatkan output sebagai berikut:  

| Index  | Title                    | Genres Parsed                      |
|--------|--------------------------|------------------------------------|
| 44896  | You Get Me               | Thriller Romance Drama             |
| 5327   | Me Without You           | Drama                              |
| 41107  | Moonlight & Mistletoe    | TV Movie Drama Comedy Romance Family |
| 10126  | The Perfect Man          | Comedy Drama Family Romance        |
| 40309  | Say One for Me           | Romance Comedy Music               |
| 1834   | The Greatest Show on Earth | Action Drama Romance             |
| 2470   | Cookie's Fortune         | Comedy Drama Thriller              |
| 7118   | Just Between Friends     | Drama Romance                      |
| 15897  | Life As We Know It       | Comedy Romance Drama               |
| 32615  | Nina Forever             | Horror Comedy Romance              |  

Ini artinya, 10 film yang paling mirip dengan film The Godfather adalah list di atas.

- Kelebihan:
    - Tidak membutuhkan data pengguna lain: Rekomendasi dibuat hanya berdasarkan fitur item (seperti genre, sinopsis, dll), cocok untuk kasus dengan data pengguna yang terbatas.
    - Mengatasi cold-start untuk item baru: Karena cukup dengan informasi konten, film baru bisa langsung direkomendasikan.
    - Konsisten dengan preferensi user: Sistem menyarankan item yang mirip dengan yang disukai user sebelumnya.
- Kekurangan:
    - Over-specialization: Sistem cenderung merekomendasikan item yang terlalu mirip dengan item sebelumnya, sehingga kurang beragam.
    - Tidak belajar dari user lain: Tidak bisa menyarankan hal-hal yang disukai user lain dengan preferensi serupa.
    - Terbatas oleh kualitas dan kelengkapan data konten: Jika deskripsi film minim atau tidak akurat, performa sistem akan turun.
### Collaborative Filtering
- Algoritma: Menggunakan model digunakan algoritma SVD (Singular Value Decomposition) dari pustaka Surprise. SVD adalah metode matrix factorization yang memecah matriks interaksi pengguna–item (user-item rating matrix) menjadi representasi tersembunyi (latent features) dari pengguna dan item. Tujuannya adalah memprediksi rating yang mungkin diberikan oleh pengguna terhadap item yang belum pernah dinilai sebelumnya.
- Output: Rekomendasi film untuk user berdasarkan rating pengguna lain yang mirip.
- top-N recommendation: Dengan kode recommend_movies(1, model, colla_fil) didapatkan output sebagai berikut:  

| Title                          |
|--------------------------------|
| Spirited Away                 |
| My Neighbor Totoro           |
| You Can Count on Me          |
| A Hard Day's Night           |
| Planet Earth II              |
| George Carlin: Jammin' in New York |
| Planet Earth                 |
| Human                        |
| The Man Who Planted Trees    |
| The Century of the Self      |  

Ini artinya, film yang yang direkomendasikan ke userId 1 adalah 10 list di atas.  

- Kelebihan:
    - Belajar dari preferensi kolektif: Sistem dapat menemukan pola tersembunyi dari banyak pengguna, menghasilkan rekomendasi yang lebih "sosial".
    - Tidak butuh fitur konten: Cukup dengan data interaksi (misalnya user–rating–film), tanpa perlu sinopsis, genre, dll.
    - Cocok untuk rekomendasi yang mengejutkan: Dapat menyarankan film yang tidak mirip tapi disukai oleh user-user serupa.
- Kekurangan:
    - Masalah cold-start: Tidak efektif untuk pengguna atau item baru yang belum punya cukup interaksi.
    - Sparsity: Dataset rating seringkali sangat jarang (banyak film belum dirating oleh user), membuat prediksi jadi sulit.
    - Rentan terhadap bias populer: Sistem cenderung menyarankan item populer dan bisa mengabaikan preferensi minoritas.

## Evaluation

### Metrik Evaluasi yang Digunakan

Untuk mengevaluasi kinerja sistem rekomendasi, digunakan dua pendekatan dengan metrik evaluasi yang sesuai dengan konteks dan tujuannya:

##### 1. Content-Based Filtering
- **Metrik Evaluasi**: Precision@K
- **Tujuan**: Mengukur proporsi rekomendasi yang relevan dari total rekomendasi yang diberikan, berdasarkan kesamaan genre dengan film acuan.
- **Formula**:
$$
\text{Precision@K} = \frac{\text{Jumlah rekomendasi relevan}}{\text{Total rekomendasi (K)}}
$$
  - Rekomendasi dianggap relevan jika memiliki setidaknya satu genre yang sama dengan film acuan.
  - Dalam kasus ini, K = 10 (10 rekomendasi teratas).

- **Hasil Evaluasi**:
  - **Film acuan**: *The Godfather* (Genre: Drama, Crime)
  - **Rekomendasi yang diberikan**:

    | Title                     | Genres                                  |
    |--------------------------|------------------------------------------|
    | You Get Me               | Thriller Romance Drama                   |
    | Me Without You           | Drama                                    |
    | Moonlight & Mistletoe    | TV Movie Drama Comedy Romance Family     |
    | The Perfect Man          | Comedy Drama Family Romance              |
    | Say One for Me           | Romance Comedy Music                     |
    | The Greatest Show on Earth | Action Drama Romance                   |
    | Cookie's Fortune         | Comedy Drama Thriller                    |
    | Just Between Friends     | Drama Romance                            |
    | Life As We Know It       | Comedy Romance Drama                     |
    | Nina Forever             | Horror Comedy Romance                    |

  - **Analisis Relevansi**: Dari 10 rekomendasi, 8 film memiliki genre *Drama*, yang sesuai dengan salah satu genre *The Godfather* (*Drama*, *Crime*). Tidak ada film yang memiliki genre *Crime*, sehingga relevansi hanya dihitung berdasarkan *Drama*.
  - **Precision@10**:
    $$
    \text{Precision@10} = \frac{8}{10} = 0.8
    $$
  - **Interpretasi**: Nilai Precision@10 sebesar 0.8 menunjukkan bahwa 80% rekomendasi relevan berdasarkan genre *Drama*. Namun, tidak adanya rekomendasi dengan genre *Crime* mengindikasikan bahwa representasi fitur konten (berbasis TF-IDF pada *overview* dan *genres*) belum sepenuhnya menangkap semua aspek genre film acuan.

---

#### 2. Collaborative Filtering (Matrix Factorization via SVD)
- **Metrik Evaluasi**: Root Mean Squared Error (RMSE)
- **Tujuan**: Mengukur seberapa jauh prediksi rating pengguna terhadap film dibandingkan dengan rating sebenarnya.
- **Formula**:
$$
\text{RMSE} = \sqrt{\frac{1}{n} \sum_{i=1}^n (\hat{r}_i - r_i)^2}
$$
  Di mana:
  - $\hat{r}_i$: rating hasil prediksi
  - $r_i$: rating aktual
  - $n$: jumlah data uji

- **Hasil Evaluasi**:
  - **RMSE**: `0.7956`
  - **Interpretasi**: Nilai RMSE 0.7956 cukup baik pada skala rating 0.5 hingga 5.0, menunjukkan bahwa model SVD memprediksi preferensi pengguna dengan akurasi memadai, dengan rata-rata kesalahan kurang dari 0.8 poin.

- **Contoh Rekomendasi untuk user ID 1**:

    | movieId | Title                                |
    |---------|--------------------------------------|
    | 5618    | Spirited Away                        |
    | 5971    | My Neighbor Totoro                   |
    | 3983    | You Can Count on Me                  |
    | 2863    | A Hard Day's Night                   |
    | 171011  | Planet Earth II                      |
    | 140265  | George Carlin: Jammin' in New York   |
    | 159817  | Planet Earth                         |
    | 143511  | Human                                |
    | 32657   | The Man Who Planted Trees            |
    | 105250  | The Century of the Self              |

---

### Analisis dan Kesimpulan

Hasil evaluasi menunjukkan performa yang baik untuk kedua pendekatan:
- **Content-Based Filtering**:
  - Precision@10 sebesar 0.8 menunjukkan bahwa sistem mampu menghasilkan rekomendasi yang relevan berdasarkan genre *Drama*. Namun, ketiadaan genre *Crime* dalam rekomendasi mengindikasikan bahwa representasi fitur konten (TF-IDF pada *overview* dan *genres*) kurang kuat dalam menangkap semua aspek genre film acuan.
  - **Keterbatasan**: Representasi teks berbasis TF-IDF mungkin tidak cukup menangkap makna semantik yang lebih dalam. Distribusi genre yang tidak seimbang juga dapat menyebabkan bias terhadap genre dominan seperti *Drama*.

- **Collaborative Filtering**:
  - RMSE 0.7956 menunjukkan bahwa prediksi rating cukup akurat, meminimalkan kesalahan dalam menyesuaikan rekomendasi dengan preferensi pengguna.
  - **Keunggulan**: Pendekatan ini efektif memanfaatkan pola preferensi pengguna lain, terutama untuk pengguna dengan riwayat rating yang cukup.

#### Temuan Utama
- **Relevansi Rekomendasi**: Pendekatan *Collaborative Filtering* lebih kuat dalam memprediksi preferensi pengguna (berdasarkan RMSE rendah), sedangkan *Content-Based Filtering* cukup baik dalam menemukan item relevan (Precision@10 = 0.8) tetapi terbatas pada genre dominan.
- **Efektivitas Pendekatan**: Kedua pendekatan efektif untuk skenario masing-masing—*Content-Based* untuk mengatasi *cold-start* (ketika data pengguna terbatas) dan *Collaborative Filtering* untuk memanfaatkan data rating pengguna.
- **Keterbatasan**:
  - *Content-Based*: Representasi fitur konten belum optimal dalam menangkap kesamaan semantik antar film, terutama untuk genre yang kurang dominan seperti *Crime*.
  - *Collaborative Filtering*: Distribusi rating yang tersebar dapat mengurangi kemampuan model untuk menemukan pola preferensi yang kuat pada beberapa pengguna.

#### Rekomendasi Pengembangan
1. **Content-Based Filtering**:
   - Gunakan representasi teks yang lebih canggih, seperti *word embeddings* (misalnya, BERT) atau kombinasi TF-IDF dengan SVD, untuk menangkap makna semantik yang lebih dalam.
   - Sertakan fitur tambahan seperti *keywords* atau *cast* untuk memperkaya representasi konten film.
2. **Collaborative Filtering**:
   - Normalisasi data rating untuk mengurangi dampak distribusi rating yang tidak merata.
   - Eksperimen dengan algoritma lain seperti KNN atau model berbasis neural network untuk meningkatkan akurasi prediksi.
3. **Pendekatan Hybrid**:
   - Gabungkan *Content-Based* dan *Collaborative Filtering* untuk memanfaatkan kelebihan keduanya, terutama untuk meningkatkan relevansi rekomendasi pada skenario *cold-start* dan pengguna dengan data terbatas.

**Kesimpulan**: Sistem rekomendasi menunjukkan performa yang kuat dengan Precision@10 sebesar 0.8 untuk *Content-Based Filtering* dan RMSE 0.7956 untuk *Collaborative Filtering*. Namun, terdapat ruang untuk perbaikan dalam representasi konten dan penanganan distribusi rating untuk meningkatkan relevansi dan akurasi rekomendasi secara keseluruhan.

**---Ini adalah bagian akhir laporan---**
