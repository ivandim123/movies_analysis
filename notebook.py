#!/usr/bin/env python
# coding: utf-8

# In[1]:


# Import library
import pandas as pd

# Path file di Drive
file_path = 'archive/movies_metadata.csv'
file_path2 = 'archive/ratings.csv'
file_path3 = 'archive/links.csv'

# Load dataset
movies = pd.read_csv(file_path, low_memory=False)  # low_memory=False supaya tidak warning data types
rating = pd.read_csv(file_path2, low_memory=False)
link = pd.read_csv(file_path3, low_memory=False)


# Pertama kita load semua dataset yang diperlukan.

# In[2]:


movies.head()


# In[3]:


movies.shape


# Terlihat fitur yang sangat banyak, ada baiknya kita melakukan filter terhadap fitur mana yang ingin digunakan.

# In[4]:


movies.info()


# In[5]:


# Menghitung jumlah NA untuk setiap fitur dan menyimpannya ke variabel missing_values
missing_values = movies.isna().sum()

# Menampilkan hasil
print("Jumlah nilai missing untuk setiap fitur:")
print(missing_values)

# Menghitung total nilai missing di seluruh dataset
total_missing = missing_values.sum()
print(f"\nTotal nilai missing di seluruh dataset: {total_missing}")


# In[6]:


print(f"Jumlah duplikasi: {movies.duplicated().sum()}")


# Pada dataset original, terlihat bahwa ada banyak N/A value dan beberapa duplikasi. Namun, bukan dataset ini yang akan dibersihkan.

# In[7]:


rating.head()


# In[8]:


rating.shape


# Pada dataset ini, hanya terdapat sedikit fitur tapi krusial. Jumlah datanya juga banyak.

# In[9]:


rating.info()


# In[10]:


# Menghitung jumlah NA untuk setiap fitur dan menyimpannya ke variabel missing_values
missing_values = rating.isna().sum()

# Menampilkan hasil
print("Jumlah nilai missing untuk setiap fitur:")
print(missing_values)

# Menghitung total nilai missing di seluruh dataset
total_missing = missing_values.sum()
print(f"\nTotal nilai missing di seluruh dataset: {total_missing}")


# In[11]:


print(f"Jumlah duplikasi: {rating.duplicated().sum()}")


# Terlihat tidak ada N/A value ataupun duplikasi dari dataset ini.

# In[16]:


link.shape


# In[12]:


link.head()


# Dataset ini sebenarnya hanya untuk merge kedua dataset di atas. Terdapat 2 fitur krusial di sini yaitu movieId dan imdbId. movieId untuk menghubungkan ke rating set, sedangkan imdbId ke movie set.

# In[13]:


# Menghitung jumlah NA untuk setiap fitur dan menyimpannya ke variabel missing_values
missing_values = link.isna().sum()

# Menampilkan hasil
print("Jumlah nilai missing untuk setiap fitur:")
print(missing_values)

# Menghitung total nilai missing di seluruh dataset
total_missing = missing_values.sum()
print(f"\nTotal nilai missing di seluruh dataset: {total_missing}")


# Di sini ada beberapa N/A value dari fitur tmdbId, namun tidak penting juga karena tidak kepakai.

# In[15]:


print(f"Jumlah duplikasi: {link.duplicated().sum()}")


# In[14]:


link['imdb_id'] = link['imdbId'].apply(lambda x: f'tt{int(x):07d}')
ratings_links = pd.merge(rating, link[['movieId', 'imdb_id']], on='movieId', how='left')
merged_data = pd.merge(ratings_links, movies[['imdb_id', 'title']], on='imdb_id', how='left')
print(merged_data.head())


# Di sini dilakukan merge dengan base nya adalah rating set. Untuk format imdbId perlu sedikit adjust karena ada sedikit perbedaan dari kedua dataset.

# In[15]:


merged_data.shape


# In[16]:


merged_data.info()


# In[17]:


# Menghitung jumlah NA untuk setiap fitur dan menyimpannya ke variabel missing_values
missing_values = merged_data.isna().sum()

# Menampilkan hasil
print("Jumlah nilai missing untuk setiap fitur:")
print(missing_values)

# Menghitung total nilai missing di seluruh dataset
total_missing = missing_values.sum()
print(f"\nTotal nilai missing di seluruh dataset: {total_missing}")


# In[18]:


print(f"Jumlah duplikasi: {merged_data.duplicated().sum()}")


# Di sini terlihat lagi bahwa ada beberapa N/A value dan duplikasi dari meerge data ini. Namun, balik lagi, kita hanya akan membersihkan dataset setelah pemilihan fitur.

# In[19]:


# Ambil hanya kolom title dan overview
movies_select = movies[['title', 'overview','genres', 'original_language']]
movies_select.head()


# Saya memilih 4 fitur ini ['title', 'overview','genres', 'original_language'] karena 4 fitur penting dan dapat merepresentasikan content-based learing.

# In[20]:


# Menghitung jumlah NA untuk setiap fitur dan menyimpannya ke variabel missing_values
missing_values = movies_select.isna().sum()

# Menampilkan hasil
print("Jumlah nilai missing untuk setiap fitur:")
print(missing_values)

# Menghitung total nilai missing di seluruh dataset
total_missing = missing_values.sum()
print(f"\nTotal nilai missing di seluruh dataset: {total_missing}")


# In[21]:


movies_select.duplicated().sum()


# In[22]:


colla_fil=merged_data[['title', 'userId','movieId', 'rating']]
colla_fil.head()


# Di sini daya memilih 4 fitur ini ['title', 'userId','movieId', 'rating'] karena 4 fitur ini yang penting untuk collaborative learning.

# In[23]:


# Menghitung jumlah NA untuk setiap fitur dan menyimpannya ke variabel missing_values
missing_values = colla_fil.isna().sum()

# Menampilkan hasil
print("Jumlah nilai missing untuk setiap fitur:")
print(missing_values)

# Menghitung total nilai missing di seluruh dataset
total_missing = missing_values.sum()
print(f"\nTotal nilai missing di seluruh dataset: {total_missing}")


# In[24]:


colla_fil.duplicated().sum()


# Terlihat kedua dataset memiliki beberapa N/A value dan duplikasi. Di sini kita akan drop semuanya karena jika dibandingkan dengan total jumlah data pada kedua dataset, kekotoran data ini hanya sedikit.

# In[25]:


movies_select=movies_select.drop_duplicates()
movies_select=movies_select.dropna()
colla_fil=colla_fil.drop_duplicates()
colla_fil=colla_fil.dropna()


# In[26]:


print(f"(jumlah data, jumlah fitur): {movies_select.shape}")
print(f"(jumlah data, jumlah fitur): {colla_fil.shape}")


# Inilah jumlah akhir data pada kedua dataset.

# In[27]:


import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

genre_counts = movies_select['genres'].value_counts().head(20)

plt.figure(figsize=(10,6))
sns.barplot(x=genre_counts.values, y=genre_counts.index)
plt.title("Distribusi Genre Film (Top 20)")
plt.xlabel("Jumlah Film")
plt.ylabel("Genre")
plt.show()

# Distribusi bahasa
language_counts = movies_select['original_language'].value_counts().head(10)
plt.figure(figsize=(10,6))
sns.barplot(x=language_counts.values, y=language_counts.index)
plt.title("Distribusi Bahasa Asli Film (Top 10)")
plt.xlabel("Jumlah Film")
plt.ylabel("Bahasa")
plt.show()


# In[28]:


# Jumlah rating per film
rating_counts = colla_fil['title'].value_counts().head(30)
plt.figure(figsize=(10,6))
sns.barplot(x=rating_counts.values, y=rating_counts.index)
plt.title("Top 30 Film dengan Jumlah Rating Terbanyak")
plt.xlabel("Jumlah Rating")
plt.ylabel("Judul Film")
plt.show()


# Di sini kita melakukan beberapa visualisai untuk analisis. Terlihat ada anomali pada genre yaitu ada data yang kosong, sepertinya ini efek dict format dari fitur ini, kita coba perbaiki hal ini.

# In[29]:


import ast

# Ubah string ke list of dict
def parse_genres(genre_str):
    try:
        genres = ast.literal_eval(genre_str)
        if isinstance(genres, list) and len(genres) > 0:
            return [g['name'] for g in genres]
        else:
            return None  # akan di-drop
    except:
        return None  # akan di-drop

# Parsing dan drop NaN
movies_select['genres_parsed'] = movies_select['genres'].apply(parse_genres)
movies_select = movies_select.dropna(subset=['genres_parsed'])

# Meledakkan list genre menjadi satu baris per genre
from itertools import chain
import pandas as pd

genre_exploded = pd.DataFrame({
    'title': movies_select['title'].repeat(movies_select['genres_parsed'].str.len()),
    'genre': list(chain.from_iterable(movies_select['genres_parsed']))
})

# Plot distribusi genre
import matplotlib.pyplot as plt
import seaborn as sns

plt.figure(figsize=(12, 6))
sns.countplot(data=genre_exploded, y='genre', order=genre_exploded['genre'].value_counts().index)
plt.title('Distribusi Genre Film')
plt.xlabel('Jumlah Film')
plt.ylabel('Genre')
plt.tight_layout()
plt.show()


# Kita sudah berhasil memperbaiki kejanggalan tadi. Representasi genre ini menjadi lebih baik.

# In[30]:


genre_exploded.head(20)


# In[68]:


movies_select.head()


# Di sini kita akan melatih kedua dataset dengan 2 algoritma untuk masing-masing dataset.
# Pertama dengan content-based learning yang berlandaskan fitur combined text yang sudah di ekstrak dengan TF-IDF lalu dilakukan pengecekan kemiripan dengan algoritma cosine similarity.
# Kedua dengan collaborative learning userId, movieId, dan rating dengan algoritma SVD dari Surprise library.

# In[33]:


import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.model_selection import train_test_split

# --- 1. Preprocessing Data ---
# Pastikan 'overview' dan 'genres_parsed' tidak null
movies_select['overview'] = movies_select['overview'].fillna('')
movies_select['genres_parsed'] = movies_select['genres_parsed'].fillna('').apply(lambda x: ' '.join(x) if isinstance(x, list) else '')

# Gabungkan overview dan genres menjadi fitur teks gabungan
movies_select['combined_text'] = movies_select['overview'] + ' ' + movies_select['genres_parsed']

# --- 2. TF-IDF dan Cosine Similarity ---
tfidf = TfidfVectorizer(stop_words='english')
tfidf_matrix = tfidf.fit_transform(movies_select['combined_text'])
cosine_sim = cosine_similarity(tfidf_matrix, tfidf_matrix)


# In[80]:


print("Bentuk cosine_sim:", cosine_sim.shape)


# In[63]:


# --- 3. Mapping Title -> Index dan movieId -> Index ---
indices = pd.Series(movies_select.index, index=movies_select['title']).drop_duplicates()


# --- 4. Fungsi Rekomendasi Berdasarkan Judul Film ---
def get_recommendations(title, top_n=10):
    # Cari index film yang sesuai dengan judul
    matching_movies = movies_select[movies_select['title'] == title]
    
    if matching_movies.empty:
        return pd.DataFrame()  # Return empty jika tidak ditemukan
    
    idx = matching_movies.index[0]
    
    # Ambil similaritas untuk film dengan index idx
    sim_scores = list(enumerate(cosine_sim[idx]))
    
    # Urutkan film berdasarkan similaritas
    sim_scores = sorted(sim_scores, key=lambda x: x[1], reverse=True)
    
    # Ambil top_n rekomendasi (skip yang pertama karena itu film itu sendiri)
    sim_scores = sim_scores[1:top_n+1]
    movie_indices = [i[0] for i in sim_scores]
    return movies_select.iloc[movie_indices][['title', 'genres_parsed']]  # Hanya return title & genres


# In[62]:


get_recommendations("The Godfather")


# Inilah rekomendasi film yang mirip dengan film The Godfather.

# In[71]:


# Cari film dengan judul "The Godfather"
movie_title = "The Godfather"
movie_data = movies_select[movies_select['title'] == movie_title]

# Pastikan kolom 'genres_parsed' ada
if not movie_data.empty and 'genres_parsed' in movies_select.columns:
    print(f"Genre untuk '{movie_title}': {movie_data['genres_parsed'].iloc[0]}")
else:
    print("Data tidak ditemukan atau kolom 'genres_parsed' tidak ada.")


# Terdapat 8 dari 10 output rekomendasi yang mempunyai genre drama yang serupa dengan film acuan, jumlah inilah yang akan dijadikan variabel untuk menghitung nilai precission.

# In[17]:


# menggunakan genre drama sebagai acuan kesamaan antara film acuan dengan output rekomendasi
precision = 8/10
f"Precision: {precision}"


# In[72]:


from surprise import Dataset, Reader
from surprise import SVD
from surprise.model_selection import train_test_split
from surprise import accuracy


# In[73]:


colla_fil.describe()


# Terlihat min value rating adalah 0.5 dan max value adalah 5, hal ini berguna untuk fungsi Reader.

# In[74]:


reader = Reader(rating_scale=(0.5, 5.0))  # sesuaikan jika ratingmu beda
data = Dataset.load_from_df(colla_fil[['userId', 'movieId', 'rating']], reader)


# In[75]:


trainset, testset = train_test_split(data, test_size=0.2, random_state=42)
model = SVD()
model.fit(trainset)


# In[76]:


predictions = model.test(testset)
rmse = accuracy.rmse(predictions)
print(f'RMSE: {rmse}')


# In[77]:


def recommend_movies(user_id, model, df, n=10):
    watched = df[df['userId'] == user_id]['movieId'].tolist()
    all_movies = df['movieId'].unique()
    not_watched = [m for m in all_movies if m not in watched]
    predictions = [model.predict(user_id, movie_id) for movie_id in not_watched]
    predictions.sort(key=lambda x: x.est, reverse=True)
    top_n = predictions[:n]
    top_movie_ids = [pred.iid for pred in top_n]
    return df[df['movieId'].isin(top_movie_ids)][['movieId', 'title']].drop_duplicates()

# Contoh pemakaian
recommend_movies(1, model, colla_fil)


# Inilah 10 rekomendasi film untuk userId 1.
