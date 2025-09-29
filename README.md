# 🌳 Decision Tree Machine Learning Application

[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://your-app-url.streamlit.app)

Aplikasi web interaktif untuk analisis dan prediksi menggunakan algoritma Decision Tree dengan interface yang modern dan user-friendly.

## ✨ Fitur Utama

- **📊 Exploratory Data Analysis**: Analisis mendalam dataset dengan visualisasi interaktif
- **🌳 Model Training**: Training Decision Tree dengan berbagai opsi hyperparameter tuning
- **📈 Model Evaluation**: Evaluasi comprehensive dengan metrics dan visualisasi
- **🔮 Interactive Prediction**: Interface prediksi real-time dengan penjelasan
- **📱 Responsive Design**: Interface modern dan responsive untuk semua perangkat

## 🚀 Demo

![Application Demo](demo.gif)

## 📋 Persyaratan

- Python 3.8+
- Dependencies yang tercantum di `requirements.txt`

## 🛠️ Instalasi

1. **Clone repository:**
   ```bash
   git clone https://github.com/Ahmadlazim-03/DecisionTree-Streamlit-MachineLearning.git
   cd DecisionTree-Streamlit-MachineLearning
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Jalankan aplikasi:**
   ```bash
   streamlit run app.py
   ```

4. **Buka browser** dan navigasi ke `http://localhost:8501`

## 📊 Data Format

Aplikasi menggunakan file Excel (`BlaBla.xlsx`) dengan struktur berikut:
- Column `A`: Target variable (variabel yang akan diprediksi)
- Column `UMUR_TAHUN`: Feature umur dalam tahun
- Columns `B-N`: Features binary (0 atau 1)

## 🎯 Cara Penggunaan

### 1. **Home Page**
- Melihat overview dataset
- Statistik dasar dan informasi aplikasi

### 2. **Exploratory Data Analysis**
- Visualisasi distribusi data
- Correlation matrix
- Analisis missing values
- Analisis berdasarkan kelompok umur

### 3. **Model Training**
- Pilih parameter training
- Opsi hyperparameter tuning:
  - Basic Training
  - Grid Search CV
  - Random Search CV
- Visualisasi feature importance

### 4. **Model Evaluation**
- Metrics evaluasi (accuracy, precision, recall, F1-score)
- Confusion matrix
- Classification report
- Visualisasi Decision Tree
- Learning curves

### 5. **Prediction Interface**
- Input manual untuk prediksi single
- Batch prediction dengan upload CSV
- Penjelasan hasil prediksi
- Feature contribution analysis

## 🔧 Konfigurasi

Anda dapat menyesuaikan parameter model melalui sidebar:
- **Max Depth**: Kedalaman maksimum pohon (1-20)
- **Min Samples Split**: Minimum sampel untuk split (2-20)
- **Min Samples Leaf**: Minimum sampel di leaf (1-20)
- **Random State**: Seed untuk reproducibility (0-100)

## 📈 Algoritma Decision Tree

Decision Tree adalah algoritma supervised learning yang bekerja dengan:

### ✅ Keunggulan:
- **Interpretable**: Mudah dipahami dan dijelaskan
- **No Preprocessing**: Tidak memerlukan normalisasi data
- **Mixed Data Types**: Menangani numerical dan categorical
- **Automatic Feature Selection**: Melakukan seleksi fitur otomatis

### ⚠️ Limitasi:
- **Overfitting**: Cenderung overfit pada data kompleks
- **Instability**: Sensitive terhadap perubahan data
- **Bias**: Bias terhadap features dengan banyak kategori

## 📊 Metrics Evaluasi

Aplikasi menyediakan berbagai metrics evaluasi:

- **Accuracy**: Proporsi prediksi yang benar
- **Precision**: True Positive / (True Positive + False Positive)
- **Recall**: True Positive / (True Positive + False Negative)
- **F1-Score**: Harmonic mean dari precision dan recall
- **Confusion Matrix**: Matriks klasifikasi detail

## 🎨 Teknologi yang Digunakan

- **[Streamlit](https://streamlit.io/)**: Framework web application
- **[Scikit-learn](https://scikit-learn.org/)**: Machine learning library
- **[Plotly](https://plotly.com/)**: Visualisasi interaktif
- **[Pandas](https://pandas.pydata.org/)**: Data manipulation
- **[NumPy](https://numpy.org/)**: Numerical computing
- **[Matplotlib](https://matplotlib.org/)**: Static plotting
- **[Seaborn](https://seaborn.pydata.org/)**: Statistical visualization

## 📁 Struktur Proyek

```
DecisionTree-Streamlit-MachineLearning/
│
├── app.py                 # Main application file
├── BlaBla.xlsx           # Dataset file
├── requirements.txt      # Python dependencies
├── README.md            # Documentation
└── .gitignore          # Git ignore file
```

## 🤝 Kontribusi

Kontribusi sangat diterima! Silakan:

1. Fork repository ini
2. Buat feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit perubahan (`git commit -m 'Add some AmazingFeature'`)
4. Push ke branch (`git push origin feature/AmazingFeature`)
5. Buat Pull Request

## 📝 License

Distributed under the MIT License. See `LICENSE` for more information.

## 📧 Contact

Ahmad Lazim - [@Ahmadlazim-03](https://github.com/Ahmadlazim-03)

Project Link: [https://github.com/Ahmadlazim-03/DecisionTree-Streamlit-MachineLearning](https://github.com/Ahmadlazim-03/DecisionTree-Streamlit-MachineLearning)

## 🙏 Acknowledgments

- [Streamlit Team](https://streamlit.io/) untuk framework yang amazing
- [Scikit-learn Contributors](https://scikit-learn.org/) untuk machine learning tools
- [Plotly Team](https://plotly.com/) untuk visualisasi interaktif yang powerful

---

⭐ **Jika aplikasi ini membantu, berikan star pada repository ini!** ⭐