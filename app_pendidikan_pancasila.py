import streamlit as st
import pandas as pd

# -----------------------------------------------------------------------------
# KONFIGURASI HALAMAN STREAMLIT
# -----------------------------------------------------------------------------
st.set_page_config(
    page_title="Media Pembelajaran Pendidikan Pancasila",
    page_icon="🇮🇩",
    layout="wide"
)

# Initialize Session State untuk Nilai & Badge
if "score_pancasila" not in st.session_state:
    st.session_state.score_pancasila = 0
if "badge_pancasila" not in st.session_state:
    st.session_state.badge_pancasila = "Warga Sadar Hukum 🐣"

def update_badge_pancasila():
    score = st.session_state.score_pancasila
    if score >= 130:
        st.session_state.badge_pancasila = "Duta Hukum Indonesia 🏆"
    elif score >= 90:
        st.session_state.badge_pancasila = "Pelopor Ketaatan Hukum 🥈"
    elif score >= 50:
        st.session_state.badge_pancasila = "Warga Taat Hukum 🥉"
    else:
        st.session_state.badge_pancasila = "Warga Sadar Hukum 🐣"

# -----------------------------------------------------------------------------
# HEADER & HERO BOX (FOKUS TUJUAN PEMBELAJARAN)
# -----------------------------------------------------------------------------
st.title("🇮🇩 Media Pembelajaran Interaktif Pendidikan Pancasila")

# Box Banner Fokus Pembelajaran
with st.container():
    st.markdown("""
    <div style="background-color: #f0f7ff; padding: 20px; border-radius: 10px; border-left: 6px solid #1e88e5; margin-bottom: 20px;">
        <h3 style="color: #0d47a1; margin-top:0;">🎯 Fokus Tujuan Pembelajaran (TP)</h3>
        <p style="font-size: 16px; color: #1565c0; margin-bottom: 8px;">
            <strong>Setelah mempelajari media interaktif ini, Anda diharapkan mampu:</strong>
        </p>
        <ol style="font-size: 15px; color: #333; margin-left: 20px; margin-bottom: 0;">
            <li><strong>Menerapkan perilaku taat hukum</strong> berdasarkan peraturan yang berlaku di masyarakat, sekolah, dan negara.</li>
            <li><strong>Menganalisis tata urutan peraturan perundang-undangan</strong> di Indonesia secara runtut dan tepat.</li>
        </ol>
    </div>
    """, unsafe_allow_html=True)

# -----------------------------------------------------------------------------
# SIDEBAR NAVIGATION & PROFIL PEMBELAJAR
# -----------------------------------------------------------------------------
st.sidebar.title("🇮🇩 Navigasi")
menu = st.sidebar.radio(
    "Pilih Zona Pembelajaran:",
    [
        "📘 Modul Interaktif",
        "⚖️ Lab Simulasi Ketaatan Hukum",
        "🎯 Kuis Evaluasi (15 Soal PG)"
    ]
)

st.sidebar.divider()
st.sidebar.subheader("👤 Profil Pembelajar")
st.sidebar.metric("Total Skor (XP)", f"{st.session_state.score_pancasila} / 150")
st.sidebar.info(f"Lencana: **{st.session_state.badge_pancasila}**")

# -----------------------------------------------------------------------------
# ZONA 1: MODUL INTERAKTIF
# -----------------------------------------------------------------------------
if menu == "📘 Modul Interaktif":
    st.header("📘 Modul Pembelajaran: Peraturan & Tata Urutan Perundang-Undangan")
    st.write("Pelajari hierarki hukum di Indonesia serta penerapannya dalam kehidupan sehari-hari.")

    tab1, tab2 = st.tabs([
        "📜 Hierarki Peraturan Perundang-Undangan (UU No. 12/2011)",
        "🏛️ Penerapan Perilaku Taat Hukum"
    ])

    with tab1:
        st.subheader("Hierarki Peraturan Perundang-Undangan di Indonesia")
        st.markdown("""
        Berdasarkan **Pasal 7 ayat (1) UU No. 12 Tahun 2011** (sebagaimana telah diubah dengan UU No. 13 Tahun 2022), 
        tata urutan peraturan perundang-undangan di Indonesia adalah sebagai berikut (berurutan dari yang tertinggi):
        """)

        # Tampilan Pyramida / Urutan Hirarki
        st.success("1. **UUD Negara Republik Indonesia Tahun 1945** (Hukum Dasar Tertulis Tertinggi)")
        st.info("2. **Ketetapan Majelis Permusyawaratan Rakyat (TAP MPR)**")
        st.warning("3. **Undang-Undang (UU) / Peraturan Pemerintah Pengganti Undang-Undang (Perppu)**")
        st.error("4. **Peraturan Pemerintah (PP)**")
        st.error("5. **Peraturan Presiden (Perpres)**")
        st.error("6. **Peraturan Daerah (Perda) Provinsi**")
        st.error("7. **Peraturan Daerah (Perda) Kabupaten/Kota**")

        st.markdown("""
        > **Prinsip Utama (Lex Superior Derogat Legi Inferiori):**  
        > Peraturan yang lebih rendah tingkatannya **tidak boleh bertentangan** dengan peraturan yang lebih tinggi.
        """)

    with tab2:
        st.subheader("Penerapan Perilaku Taat Hukum dalam Berbagai Lingkungan")
        
        col1, col2 = st.columns(2)
        with col1:
            st.markdown("### 🏠 Lingkungan Keluarga & Sekolah")
            st.markdown("""
            * **Keluarga:** Mematuhi aturan orang tua, menjaga nama baik keluarga, dan melaksanakan pembagian tugas rumah.
            * **Sekolah:** Menggunakan seragam sesuai ketentuan, datang tepat waktu, serta tidak melakukan *bullying* atau kecurangan saat ujian.
            """)
        
        with col2:
            st.markdown("### 🌐 Lingkungan Masyarakat & Negara")
            st.markdown("""
            * **Masyarakat:** Menjaga ketertiban lingkungan, mematuhi norma adat/RT, serta menjaga kebersihan fasilitas umum.
            * **Negara:** Memiliki SIM saat berkendara, membayar pajak tepat waktu, serta bijak dalam bermedia sosial (taat UU ITE).
            """)

# -----------------------------------------------------------------------------
# ZONA 2: LAB SIMULASI KETAATAN HUKUM
# -----------------------------------------------------------------------------
elif menu == "⚖️ Lab Simulasi Ketaatan Hukum":
    st.header("⚖️ Lab Simulasi Analisis Hukum Interaktif")
    st.write("Uji pemahamanmu tentang hierarki aturan dan penerapan perilaku taat hukum dalam studi kasus nyata!")

    st.subheader("1. Uji Pengujian Peraturan (Judicial Review)")
    st.write("Jika terjadi pertentangan antar peraturan, lembaga manakah yang berwenang mengujinya?")
    
    peraturan_uji = st.selectbox(
        "Pilih Norma Peraturan yang Diuji:",
        [
            "Peraturan Daerah (Perda) bertentangan dengan Undang-Undang (UU)",
            "Undang-Undang (UU) bertentangan dengan UUD NRI Tahun 1945"
        ]
    )

    if peraturan_uji == "Peraturan Daerah (Perda) bertentangan dengan Undang-Undang (UU)":
        st.info("🔍 **Lembaga Penguji:** **Mahkamah Agung (MA)**")
        st.caption("Alasan: MA berwenang menguji peraturan di bawah undang-undang terhadap undang-undang.")
    else:
        st.info("🔍 **Lembaga Penguji:** **Mahkamah Konstitusi (MK)**")
        st.caption("Alasan: MK berwenang menguji undang-undang terhadap UUD NRI 1945.")

    st.divider()

    st.subheader("2. Simulasi Pengambilan Keputusan Taat Hukum")
    st.write("Pilih skenario kasus di bawah ini untuk melihat dampaknya:")

    skenario = st.selectbox(
        "Pilih Skenario Kasus:",
        [
            "Skenario A: Mengendarai motor tanpa SIM dan helm karena jarak rumah dekat.",
            "Skenario B: Menyebarkan berita hoax di media sosial tanpa verifikasi.",
            "Skenario C: Mengikuti musyawarah RT dan menerima keputusan bersama."
        ]
    )

    if skenario == "Skenario A: Mengendarai motor tanpa SIM dan helm karena jarak rumah dekat.":
        st.error("❌ **Pelanggaran:** UU No. 22 Tahun 2009 tentang Lalu Lintas dan Angkutan Jalan.")
        st.warning("⚠️ **Dampak:** Mempertaruhkan keselamatan diri, berisiko ditilang, dan merugikan pengguna jalan lain.")
    elif skenario == "Skenario B: Menyebarkan berita hoax di media sosial tanpa verifikasi.":
        st.error("❌ **Pelanggaran:** UU ITE (Informasi dan Transaksi Elektronik).")
        st.warning("⚠️ **Dampak:** Memicu kegaduhan publik, merusak reputasi orang lain, dan berisiko ancaman pidana.")
    else:
        st.success("✅ **Perilaku Taat Hukum:** Menerapkan norma kemasyarakatan dan nilai Pancasila Sila ke-4.")
        st.info("💡 **Dampak:** Terciptanya lingkungan harmonis, aman, dan tertib.")

# -----------------------------------------------------------------------------
# ZONA 3: KUIS EVALUASI (15 SOAL PG)
# -----------------------------------------------------------------------------
elif menu == "🎯 Kuis Evaluasi (15 Soal PG)":
    st.header("🎯 Kuis Evaluasi Pendidikan Pancasila (15 Soal PG)")
    st.write("Jawablah seluruh pertanyaan di bawah ini untuk menguji pemahaman Anda!")

    questions = [
        {
            "q": "1. Berdasarkan UU No. 12 Tahun 2011, peraturan perundang-undangan tertinggi di Indonesia adalah...",
            "options": ["Ketetapan MPR", "UUD NRI Tahun 1945", "Undang-Undang / Perppu", "Peraturan Presiden"],
            "answer": "UUD NRI Tahun 1945"
        },
        {
            "q": "2. Peraturan Pemerintah Pengganti Undang-Undang (Perppu) diterbitkan oleh Presiden dalam keadaan...",
            "options": ["Pemberontakan daerah", "Kekosongan kas negara", "Kegentingan yang memaksa", "Permintaan DPR"],
            "answer": "Kegentingan yang memaksa"
        },
        {
            "q": "3. Lembaga negara yang berwenang menguji Undang-Undang terhadap UUD 1945 adalah...",
            "options": ["Mahkamah Agung", "Mahkamah Konstitusi", "Komisi Yudisial", "Dewan Perwakilan Rakyat"],
            "answer": "Mahkamah Konstitusi"
        },
        {
            "q": "4. Asas yang menyatakan bahwa peraturan yang lebih rendah tidak boleh bertentangan dengan peraturan yang lebih tinggi adalah...",
            "options": ["Lex Superior Derogat Legi Inferiori", "Lex Specialis Derogat Legi Generali", "Lex Posterior Derogat Legi Priori", "Asas Legaliatas"],
            "answer": "Lex Superior Derogat Legi Inferiori"
        },
        {
            "q": "5. Lembaga yang berwenang melakukan pengujian Peraturan Daerah (Perda) terhadap Undang-Undang adalah...",
            "options": ["Mahkamah Konstitusi", "Mahkamah Agung", "Presiden", "DPRD"],
            "answer": "Mahkamah Agung"
        },
        {
            "q": "6. Salah satu contoh perilaku taat hukum di lingkungan sekolah adalah...",
            "options": ["Membayar pajak tepat waktu", "Menggunakan helm saat naik motor", "Datang tepat waktu dan mematuhi tata tertib sekolah", "Mengikuti siskamling malam hari"],
            "answer": "Datang tepat waktu dan mematuhi tata tertib sekolah"
        },
        {
            "q": "7. Kedudukan Peraturan Daerah (Perda) Kabupaten/Kota dalam tata urutan peraturan perundang-undangan terletak di...",
            "options": ["Atas Perda Provinsi", "Bawah Perda Provinsi", "Sejajar dengan Perpres", "Atas Peraturan Pemerintah"],
            "answer": "Bawah Perda Provinsi"
        },
        {
            "q": "8. Peraturan tertulis yang memuat norma hukum yang mengikat secara umum dan dibentuk oleh lembaga negara atau pejabat berwenang disebut...",
            "options": ["Norma Adat", "Peraturan Perundang-undangan", "Sanksi Sosial", "Kebiasaan"],
            "answer": "Peraturan Perundang-undangan"
        },
        {
            "q": "9. Undang-Undang dibentuk oleh Dewan Perwakilan Rakyat (DPR) dengan persetujuan bersama...",
            "options": ["Presiden", "Mahkamah Agung", "Ketetapan MPR", "Badan Pemeriksa Keuangan"],
            "answer": "Presiden"
        },
        {
            "q": "10. Contoh bentuk ketaatan terhadap norma hukum lalu lintas di jalan raya adalah...",
            "options": ["Mengendarai sepeda motor dengan kecepatan tinggi saat sepi", "Memiliki SIM dan menggunakan helm berstandar SNI", "Menerobos lampu merah jika terburu-buru", "Parkir di bawah rambu dilarang parkir"],
            "answer": "Memiliki SIM dan menggunakan helm berstandar SNI"
        },
        {
            "q": "11. Akibat yang timbul apabila masyarakat tidak memiliki kesadaran taat hukum adalah...",
            "options": ["Terciptanya ketertiban umum", "Timbulnya kekacauan dan ketidakadilan", "Meningkatnya kesejahteraan masyarakat", "Terwujudnya keamanan lingkungan"],
            "answer": "Timbulnya kekacauan dan ketidakadilan"
        },
        {
            "q": "12. Peraturan Presiden (Perpres) ditetapkan oleh Presiden untuk menjalankan perintah...",
            "options": ["Perda Provinsi", "Peraturan Daerah Kabupaten/Kota", "Peraturan Pemerintah atau UU", "Ketetapan RT/RW"],
            "answer": "Peraturan Pemerintah atau UU"
        },
        {
            "q": "13. Menjaga kebersihan fasilitas umum dan tidak merusak sarana publik merupakan bentuk penerapan perilaku taat hukum di lingkungan...",
            "options": ["Keluarga", "Sekolah", "Masyarakat dan Negara", "Internasional"],
            "answer": "Masyarakat dan Negara"
        },
        {
            "q": "14. Sanksi bagi seseorang yang melanggar norma hukum bersifat...",
            "options": ["Tidak tegas dan fleksibel", "Tegas, nyata, dan mengikat", "Berupa pengucilan saja", "Diserahkan pada keputusan pribadi"],
            "answer": "Tegas, nyata, dan mengikat"
        },
        {
            "q": "15. Salah satu peranan penting hukum dalam kehidupan berbangsa dan bernegara adalah...",
            "options": ["Membatasi hak warga negara secara sewenang-wenang", "Mewujudkan keadilan, ketertiban, dan kepastian hukum", "Memberi kebebasan tanpa batas bagi pejabat", "Menghapus norma-norma adat"],
            "answer": "Mewujudkan keadilan, ketertiban, dan kepastian hukum"
        }
    ]

    with st.form("quiz_pancasila_form"):
        user_answers = []
        for i, q in enumerate(questions):
            st.markdown(f"**{q['q']}**")
            ans = st.radio(
                f"Pilih jawaban nomor {i+1}:",
                q["options"],
                key=f"q_pancasila_{i}",
                index=None
            )
            user_answers.append(ans)
            st.divider()

        submitted = st.form_submit_button("Kirim Jawaban & Hitung XP 🏆")

    if submitted:
        score_counter = 0
        unanswered = False

        for i, q in enumerate(questions):
            if user_answers[i] is None:
                unanswered = True
            elif user_answers[i] == q["answer"]:
                score_counter += 10

        if unanswered:
            st.warning("Harap jawab semua 15 pertanyaan terlebih dahulu!")
        else:
            st.session_state.score_pancasila = score_counter
            update_badge_pancasila()

            st.balloons()
            st.success(f"🎉 Kuis Selesai! Skor Anda: **{st.session_state.score_pancasila} / 150 XP**")
            st.info(f"Gelar Anda saat ini: **{st.session_state.badge_pancasila}**")

            recap_data = {
                "No": [i+1 for i in range(15)],
                "Jawaban Anda": [str(ans) if ans is not None else "Belum dijawab" for ans in user_answers],
                "Jawaban Benar": [q["answer"] for q in questions],
                "Status": ["✅ Benar" if user_answers[i] == questions[i]["answer"] else "❌ Salah" for i in range(15)]
            }

            df_recap = pd.DataFrame(recap_data)
            st.subheader("📊 Rekapitulasi Hasil Jawaban")
            st.dataframe(df_recap, use_container_width=True, hide_index=True)
