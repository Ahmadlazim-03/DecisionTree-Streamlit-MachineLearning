import streamlit as st
import pandas as pd
import numpy as np
from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
import warnings
warnings.filterwarnings('ignore')

# Page configuration
st.set_page_config(
    page_title="🌳 Decision Tree Classifier",
    page_icon="🌳",
    layout="centered"
)

# Title
st.title("🌳 Decision Tree Classifier")
st.markdown("### Aplikasi Klasifikasi Sederhana menggunakan Decision Tree")

# Load data
@st.cache_data
def load_data():
    try:
        df = pd.read_excel('BlaBla.xlsx')
        if df['UMUR_TAHUN'].dtype == 'object':
            df['UMUR_TAHUN'] = pd.to_numeric(df['UMUR_TAHUN'], errors='coerce')
            df = df.dropna(subset=['UMUR_TAHUN'])
        df['UMUR_TAHUN'] = df['UMUR_TAHUN'].astype(int)
        return df
    except Exception as e:
        st.error(f"Error loading data: {str(e)}")
        return None

df = load_data()

if df is not None:
    # Train model automatically
    if 'model' not in st.session_state:
        X = df.drop('A', axis=1)
        y = df['A']
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
        
        model = DecisionTreeClassifier(max_depth=5, random_state=42)
        model.fit(X_train, y_train)
        
        st.session_state.model = model
        st.session_state.feature_names = X.columns.tolist()
        st.session_state.accuracy = accuracy_score(y_test, model.predict(X_test))
    
    # Show model info
    st.success(f"✅ Model siap digunakan (Akurasi: {st.session_state.accuracy:.3f})")
    
    # Input section
    st.markdown("---")
    st.subheader("🔮 Klasifikasi / Prediksi Input")
    
    # Create input form like in the module
    with st.form("prediction_form"):
        st.markdown("### CONTOH INPUT")
        
        # Age input
        umur_pasien = st.number_input("Umur Pasien = ", min_value=0, max_value=100, value=30)
        
        # Gender
        st.markdown("Isi Jenis kelamin dengan 0 jika Perempuan dan dan 1 jika Laki-Laki")
        jenis_kelamin = st.selectbox("Jenis Kelamin Pasien = ", [0, 1])
        
        # Medical conditions
        st.markdown("Isi Y jika mengalami dan N jika tidak")
        
        col1, col2 = st.columns(2)
        
        with col1:
            c_val = st.selectbox("Apakah pasien mengalami C? = ", ["y", "n"])
            d_val = st.selectbox("Apakah pasien mengalami D? = ", ["y", "n"])
            e_val = st.selectbox("Apakah pasien mengalami E? = ", ["y", "n"])
            f_val = st.selectbox("Apakah pasien mengalami F? = ", ["y", "n"])
            g_val = st.selectbox("Apakah pasien mengalami G? = ", ["y", "n"])
            h_val = st.selectbox("Apakah pasien mengalami H? = ", ["y", "n"])
        
        with col2:
            i_val = st.selectbox("Apakah pasien mengalami I? = ", ["y", "n"])
            j_val = st.selectbox("Apakah pasien mengalami J? = ", ["y", "n"])
            k_val = st.selectbox("Apakah pasien mengalami K? = ", ["y", "n"])
            l_val = st.selectbox("Apakah pasien mengalami L? = ", ["y", "n"])
            m_val = st.selectbox("Apakah M? = ", ["y", "n"])
        
        submit_button = st.form_submit_button("🔍 Klasifikasi", use_container_width=True)
    
    if submit_button:
        # Convert inputs to model format
        def convert_yn(val):
            return 1 if val == "y" else 0
        
        # Create input array (matching dataset column order)
        input_data = [
            umur_pasien,        # UMUR_TAHUN
            jenis_kelamin,      # B
            convert_yn(c_val),  # C
            convert_yn(d_val),  # D
            convert_yn(e_val),  # E
            convert_yn(f_val),  # F
            convert_yn(g_val),  # G
            convert_yn(h_val),  # H
            convert_yn(i_val),  # I
            convert_yn(j_val),  # J
            convert_yn(k_val),  # K
            convert_yn(l_val),  # L
            convert_yn(m_val),  # M
            0                   # N (default)
        ]
        
        # Make prediction
        input_df = pd.DataFrame([input_data], columns=st.session_state.feature_names)
        prediction = st.session_state.model.predict(input_df)[0]
        
        # Display results
        st.markdown("---")
        st.subheader("Hasil:")
        
        # Show formatted output like in the module
        output_text = f"""
**CONTOH INPUT**
Umur Pasien = {umur_pasien}
Isi Jenis kelamin dengan 0 jika Perempuan dan dan 1 jika Laki-Laki
Jenis Kelamin Pasien = {jenis_kelamin}
Isi Y jika mengalami dan N jika tidak
Apakah pasien mengalami C? = {c_val}
Apakah pasien mengalami D? = {d_val}
Apakah pasien mengalami E? = {e_val}
Apakah pasien mengalami F? = {f_val}
Apakah pasien mengalami G? = {g_val}
Apakah pasien mengalami H? = {h_val}
Apakah pasien mengalami I? = {i_val}
Apakah pasien mengalami J? = {j_val}
Apakah pasien mengalami K? = {k_val}
Apakah pasien mengalami L? = {l_val}
Apakah M? = {m_val}

kode umur pasien adalah {prediction}
{input_data}
        """
        
        # Display in code block for terminal look
        st.code(output_text, language=None)
        
        # Show final classification result
        if prediction == 1:
            result_text = "Pasien Positive"
            color = "#ff6b6b"
        elif prediction == 2:
            result_text = "Pasien Negative"
            color = "#51cf66"
        elif prediction == 3:
            result_text = "Pasien Ringan"
            color = "#ffd43b"
        elif prediction == 5:
            result_text = "Pasien Berat"
            color = "#9775fa"
        else:
            result_text = f"Klasifikasi {prediction}"
            color = "#339af0"
        
        # Final result display
        st.markdown(f"""
        <div style="
            background: {color}; 
            padding: 2rem; 
            border-radius: 10px; 
            color: white; 
            text-align: center; 
            margin: 2rem 0; 
            font-size: 2rem; 
            font-weight: bold;
            box-shadow: 0 4px 8px rgba(0,0,0,0.1);
        ">
            {result_text}
        </div>
        """, unsafe_allow_html=True)

else:
    st.error("❌ Gagal memuat dataset. Pastikan file 'BlaBla.xlsx' tersedia.")
    
# Footer
st.markdown("---")
st.markdown("**🌳 Decision Tree Classifier** - Aplikasi Sederhana untuk Klasifikasi Data")