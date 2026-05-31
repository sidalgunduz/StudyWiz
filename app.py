import streamlit as st

from src.config import GOOGLE_API_KEY, configure_gemini, configure_tesseract
from src.gemini_utils import (
    answer_question_with_context,
    extract_key_concepts,
    summarize_chunks,
)
from src.pdf_utils import (
    extract_pdf_pages,
    split_pages_into_chunks,
)
from src.quiz_utils import generate_quiz_questions
from src.rag_utils import (
    build_faiss_index,
    load_embedding_model,
    retrieve_relevant_chunks,
)
from src.ui import (
    inject_css,
    render_empty_file_card,
    render_file_card,
    render_footer,
    render_hero,
    render_metric_card,
    render_panel,
    render_sidebar_logo,
    render_upload_card,
)


def format_file_size(size_bytes):
    if size_bytes is None:
        return "Bilinmeyen boyut"

    size_mb = size_bytes / (1024 * 1024)

    if size_mb >= 1:
        return f"{size_mb:.2f} MB"

    size_kb = size_bytes / 1024
    return f"{size_kb:.1f} KB"


st.set_page_config(
    page_title="StudyWiz",
    page_icon="📘",
    layout="wide"
)

inject_css()
configure_gemini()
configure_tesseract()

embedding_model = load_embedding_model()


# =========================
# SIDEBAR
# =========================

with st.sidebar:
    render_sidebar_logo()

    st.markdown("""
    <div class="sidebar-section">
        <div class="sidebar-section-title">OCR & Okuma Ayarları ⚙️</div>
    </div>
    """, unsafe_allow_html=True)

    use_ocr = st.checkbox(
        "OCR kullan",
        value=True,
        help="Görsel/screenshot sayfalardaki yazıları okumak için kullanılır."
    )

    force_ocr = st.checkbox(
        "Tüm sayfalarda OCR çalıştır",
        value=False,
        help="Daha iyi sonuç verir fakat işlem süresini artırır."
    )

    ocr_lang = st.selectbox(
        "OCR dili",
        ["tur+eng", "eng", "tur"],
        index=0
    )

    ocr_threshold = st.slider(
        "OCR eşiği",
        min_value=20,
        max_value=300,
        value=80,
        step=10,
        help="Normal metin bu karakter sayısından azsa OCR denenir."
    )


# =========================
# HERO + UPLOAD
# =========================

render_hero()

upload_col, file_col = st.columns([1, 1])

with upload_col:
    render_upload_card()
    uploaded_file = st.file_uploader(
        "PDF seç veya sürükleyip bırak",
        type=["pdf"],
        label_visibility="collapsed"
    )

with file_col:
    if uploaded_file is not None:
        render_file_card(
            uploaded_file.name,
            format_file_size(uploaded_file.size)
        )
    else:
        render_empty_file_card()


if uploaded_file is None:
    st.info("Devam etmek için bir PDF dosyası yükle.")
    st.stop()


# =========================
# PDF İŞLEME
# =========================

with st.spinner("PDF okunuyor ve işleniyor... OCR açıksa bu işlem biraz sürebilir."):
    pages, total_pages, ocr_errors = extract_pdf_pages(
        uploaded_file,
        use_ocr=use_ocr,
        force_ocr=force_ocr,
        ocr_lang=ocr_lang,
        ocr_threshold=ocr_threshold
    )

    chunks = split_pages_into_chunks(pages)

    if len(chunks) == 0:
        st.error("PDF içinden okunabilir metin çıkarılamadı. OCR ayarlarını kontrol et veya Tesseract kurulumunu doğrula.")
        st.stop()

    index, embeddings = build_faiss_index(chunks, embedding_model)


ocr_page_count = sum(1 for page in pages if "OCR" in page.get("source", ""))


st.success(
    f"PDF başarıyla işlendi. Toplam sayfa: {total_pages} | "
    f"Okunan sayfa: {len(pages)} | "
    f"Okunan parça: {len(chunks)} | "
    f"OCR kullanılan sayfa: {ocr_page_count}"
)


metric_col1, metric_col2, metric_col3, metric_col4 = st.columns(4)

with metric_col1:
    render_metric_card(
        icon="📄",
        label="Toplam Sayfa",
        value=total_pages,
        desc="PDF sayfası",
        color_class="metric-icon-blue"
    )

with metric_col2:
    render_metric_card(
        icon="✅",
        label="Okunan Sayfa",
        value=len(pages),
        desc="Okunan sayfa",
        color_class="metric-icon-green"
    )

with metric_col3:
    render_metric_card(
        icon="🧩",
        label="Metin Parçası",
        value=len(chunks),
        desc="Metin bölümü",
        color_class="metric-icon-purple"
    )

with metric_col4:
    render_metric_card(
        icon="🔍",
        label="OCR Sayfası",
        value=ocr_page_count,
        desc="OCR sayfası",
        color_class="metric-icon-orange"
    )


if ocr_errors:
    with st.expander("OCR sırasında oluşan uyarılar"):
        for err in ocr_errors:
            st.warning(err)


with st.sidebar:
    st.markdown("""
    <div class="sidebar-section">
        <div class="sidebar-section-title">Sistem Bilgisi ℹ️</div>
    """, unsafe_allow_html=True)

    if GOOGLE_API_KEY:
        api_status = "Bağlı"
    else:
        api_status = "Eksik"

    st.markdown(f"""
        <div class="sidebar-small">
            <b>Gemini API:</b> <span class="status-pill">{api_status}</span><br><br>
            <b>Embedding Modeli:</b><br> MiniLM-L12-v2<br><br>
            <b>Vektör Veritabanı:</b><br> FAISS<br><br>
            <b>Toplam sayfa:</b> {total_pages}<br>
            <b>Okunan sayfa:</b> {len(pages)}<br>
            <b>Metin parçası:</b> {len(chunks)}<br>
            <b>OCR sayfası:</b> {ocr_page_count}
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="sidebar-section">
        <div class="sidebar-section-title">💡 İpucu</div>
        <div class="sidebar-small">
            Sorularını açık ve net yazarsan StudyWiz PDF içinde daha doğru parçaları bulur.
        </div>
    </div>
    """, unsafe_allow_html=True)


tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "💬 Soru-Cevap",
    "📝 Ders Özeti",
    "🔑 Kavram Haritası",
    "🧪 Sınav Modu",
    "📄 PDF Metni"
])


# =========================
# SORU CEVAP
# =========================

with tab1:
    render_panel(
        "💬 Akıllı Soru-Cevap",
        "PDF içeriğine göre soru sor, detaylı cevap al ve cevabın hangi kaynak parçalara dayandığını gör."
    )

    left_col, right_col = st.columns([1, 1.1])

    with left_col:
        with st.container(border=True):
            st.markdown("### 💭 Sorunu Yaz")

            question = st.text_area(
                "Sorunuzu yazın",
                placeholder="Örnek: Transformer mimarisinin en önemli özelliği nedir?",
                height=120
            )

            max_top_k = min(8, len(chunks))
            default_top_k = min(5, max_top_k)

            top_k = st.slider(
                "Kaç ilgili parça kullanılsın?",
                min_value=1,
                max_value=max_top_k,
                value=default_top_k
            )

            answer_button = st.button("🚀 Cevapla")

    with right_col:
        with st.container(border=True):
            st.markdown("### 📌 Cevap Alanı")

            if answer_button:
                if not question.strip():
                    st.warning("Lütfen bir soru yaz.")
                else:
                    with st.spinner("İlgili sayfalar bulunuyor ve cevap hazırlanıyor..."):
                        relevant_chunks = retrieve_relevant_chunks(
                            question,
                            chunks,
                            index,
                            embedding_model,
                            top_k=top_k
                        )

                        answer = answer_question_with_context(question, relevant_chunks)

                    st.success(answer)

                    st.markdown("### 📚 Kullanılan Kaynak Parçalar")

                    for i, chunk in enumerate(relevant_chunks, start=1):
                        with st.expander(
                            f"Kaynak {i} · Sayfa {chunk['page']} · "
                            f"Okuma: {chunk.get('source', 'Bilinmiyor')} · "
                            f"Benzerlik: {chunk['score']:.3f}"
                        ):
                            st.write(chunk["text"])
            else:
                st.info("Sorunu yazıp Cevapla butonuna basınca sonuç burada görünecek.")


# =========================
# ÖZET
# =========================

with tab2:
    render_panel(
        "📝 Ders Özeti",
        "PDF içeriğini kısa, sınavlık veya detaylı özet formatında analiz et."
    )

    summary_type = st.selectbox(
        "Özet türü seç",
        ["Kısa Özet", "Sınavlık Özet", "Detaylı Özet"]
    )

    if st.button("📝 Özet Çıkar"):
        with st.spinner("PDF özetleniyor... Bu işlem PDF uzunluğuna göre biraz sürebilir."):
            summary = summarize_chunks(chunks, summary_type)

        st.markdown("### Oluşturulan Özet")
        st.markdown(summary)


# =========================
# ANAHTAR KAVRAMLAR
# =========================

with tab3:
    render_panel(
        "🔑 Kavram Haritası",
        "PDF içerisindeki önemli kavramları, kısa açıklamaları ve geçtiği sayfaları çıkar."
    )

    if st.button("🔑 Anahtar Kavramları Listele"):
        with st.spinner("Anahtar kavramlar çıkarılıyor..."):
            concepts = extract_key_concepts(chunks)

        st.markdown("### Anahtar Kavramlar")
        st.markdown(concepts)


# =========================
# SINAV MODU
# =========================

with tab4:
    render_panel(
        "🧪 İnteraktif Sınav Modu",
        "PDF içeriğine göre soru oluştur, cevapları işaretle ve anında doğru-yanlış analizi al."
    )

    settings_col1, settings_col2, settings_col3 = st.columns(3)

    with settings_col1:
        question_type = st.selectbox(
            "Soru türü seç",
            [
                "Test Sorusu",
                "Doğru-Yanlış Sorusu",
                "Karışık Soru"
            ]
        )

    with settings_col2:
        difficulty = st.selectbox(
            "Zorluk seviyesi seç",
            [
                "Kolay",
                "Orta",
                "Zor"
            ],
            index=1
        )

    with settings_col3:
        question_count = st.slider(
            "Kaç soru üretilecek?",
            min_value=3,
            max_value=20,
            value=5
        )

    max_possible_chunks = max(1, min(30, len(chunks)))

    max_chunks_for_questions = st.slider(
        "Soru üretimi için kaç PDF parçası kullanılsın?",
        min_value=1,
        max_value=max_possible_chunks,
        value=min(15, max_possible_chunks),
        help="Değer artarsa PDF daha geniş taranır ama Gemini kotası daha fazla kullanılır."
    )

    if "quiz_questions" not in st.session_state:
        st.session_state.quiz_questions = []

    if "quiz_submitted" not in st.session_state:
        st.session_state.quiz_submitted = False

    if "quiz_answers" not in st.session_state:
        st.session_state.quiz_answers = {}

    if st.button("🧪 Sınav Sorularını Oluştur"):
        with st.spinner("Sınav soruları hazırlanıyor..."):
            quiz_questions, raw_response = generate_quiz_questions(
                chunks=chunks,
                question_type=question_type,
                difficulty=difficulty,
                question_count=question_count,
                max_chunks=max_chunks_for_questions
            )

        if len(quiz_questions) == 0:
            st.error("Sorular JSON formatında üretilemedi. Gemini çıktısı aşağıda gösterildi.")
            st.write(raw_response)
        else:
            st.session_state.quiz_questions = quiz_questions
            st.session_state.quiz_submitted = False
            st.session_state.quiz_answers = {}
            st.success(f"{len(quiz_questions)} soru oluşturuldu. Şimdi cevapları işaretleyebilirsin.")

    quiz_questions = st.session_state.quiz_questions

    if quiz_questions:
        st.markdown("### Sorular")

        with st.form("quiz_form"):
            user_answers = {}

            for i, q in enumerate(quiz_questions, start=1):
                st.markdown(f"### Soru {i}")

                if q.get("topic"):
                    st.caption(f"Konu: {q.get('topic')}")

                st.write(q["question"])

                options = q.get("options", {})
                option_keys = list(options.keys())
                radio_options = ["Seçiniz"] + option_keys

                selected = st.radio(
                    label="Cevabını seç",
                    options=radio_options,
                    key=f"quiz_question_{i}",
                    format_func=lambda x, opts=options: "Seçiniz" if x == "Seçiniz" else f"{x}) {opts.get(x, x)}"
                )

                user_answers[str(i)] = selected
                st.divider()

            submitted = st.form_submit_button("✅ Cevapları Kontrol Et")

            if submitted:
                st.session_state.quiz_answers = user_answers
                st.session_state.quiz_submitted = True

        if st.session_state.quiz_submitted:
            st.markdown("## Sonuçlar")

            correct_count = 0
            total_count = len(quiz_questions)

            for i, q in enumerate(quiz_questions, start=1):
                user_answer = st.session_state.quiz_answers.get(str(i), "Seçiniz")
                correct_answer = str(q.get("correct_answer", "")).strip()

                if user_answer == correct_answer:
                    correct_count += 1

            score = (correct_count / total_count) * 100 if total_count > 0 else 0

            result_col1, result_col2, result_col3 = st.columns(3)

            with result_col1:
                st.metric("Doğru Sayısı", correct_count)

            with result_col2:
                st.metric("Toplam Soru", total_count)

            with result_col3:
                st.metric("Başarı", f"%{score:.1f}")

            st.divider()

            for i, q in enumerate(quiz_questions, start=1):
                user_answer = st.session_state.quiz_answers.get(str(i), "Seçiniz")
                correct_answer = str(q.get("correct_answer", "")).strip()
                options = q.get("options", {})
                explanation = q.get("explanation", "")

                st.markdown(f"### Soru {i}")
                st.write(q["question"])

                if user_answer == "Seçiniz":
                    st.warning("Bu soruyu boş bıraktın.")
                    st.info(
                        f"Doğru cevap: {correct_answer}) {options.get(correct_answer, correct_answer)}"
                    )

                elif user_answer == correct_answer:
                    st.success(
                        f"Doğru cevap verdin: {user_answer}) {options.get(user_answer, user_answer)}"
                    )

                else:
                    st.error(
                        f"Yanlış cevap verdin. Senin cevabın: {user_answer}) {options.get(user_answer, user_answer)}"
                    )
                    st.info(
                        f"Doğru cevap: {correct_answer}) {options.get(correct_answer, correct_answer)}"
                    )

                if explanation:
                    st.markdown("**Açıklama:**")
                    st.write(explanation)

                st.divider()

            if st.button("🔄 Yeni Sınav Oluştur"):
                st.session_state.quiz_questions = []
                st.session_state.quiz_submitted = False
                st.session_state.quiz_answers = {}
                st.rerun()


# =========================
# PDF METNİ
# =========================

with tab5:
    render_panel(
        "📄 PDF Metni",
        "Normal metin ve OCR ile çıkarılan sayfa içeriklerini incele."
    )

    full_text = ""

    for page in pages:
        source = page.get("source", "Bilinmiyor")
        full_text += f"\n\n--- Sayfa {page['page']} | Okuma türü: {source} ---\n{page['text']}"

    st.text_area("Çıkarılan metin", full_text[:30000], height=500)


render_footer()