import google.generativeai as genai
import streamlit as st

from src.config import GEMINI_MODEL_NAME, GOOGLE_API_KEY


def ask_gemini(prompt):
    if not GOOGLE_API_KEY:
        return "Google API Key bulunamadı. Lütfen .env dosyasına GOOGLE_API_KEY ekle."

    try:
        model = genai.GenerativeModel(GEMINI_MODEL_NAME)
        response = model.generate_content(prompt)
        return response.text

    except Exception as e:
        error_text = str(e)

        if "429" in error_text or "quota" in error_text.lower() or "ResourceExhausted" in error_text:
            return """
Gemini API kota limiti aşıldı.

Bu kod hatası değil. API key çalışıyor ama ücretsiz kullanım limiti dolmuş olabilir.

Çözüm:
- Birkaç dakika bekleyip tekrar deneyin.
- Daha kısa soru sorun.
- Daha az kaynak parça seçin.
- Google AI Studio üzerinden kotanızı kontrol edin.
"""

        if "404" in error_text or "not found" in error_text.lower():
            return f"""
Gemini model adıyla ilgili hata oluştu.

Şu an kullanılan model:
{GEMINI_MODEL_NAME}

Hata:
{error_text}

Çözüm:
GEMINI_MODEL_NAME değerini farklı bir modelle deneyin.
Örnek:
gemini-2.0-flash
gemini-2.5-flash-lite
"""

        return f"Gemini API hatası oluştu:\n\n{error_text}"


def answer_question_with_context(question, relevant_chunks):
    context = ""

    for i, chunk in enumerate(relevant_chunks, start=1):
        context += f"\n\n[Kaynak {i} - Sayfa {chunk['page']} - Okuma türü: {chunk.get('source', 'Bilinmiyor')}]\n{chunk['text']}"

    prompt = f"""
Sen StudyWiz adlı bir PDF ders notu soru-cevap agentısın.

Kurallar:
- Sadece verilen PDF bağlamına göre cevap ver.
- PDF bağlamında cevap yoksa "Bu sorunun cevabı yüklenen PDF içinde bulunamadı." de.
- Cevabı Türkçe, açık ve öğrenciye anlatır gibi ver.
- Gereksiz uzun yazma.
- Cevabın sonunda kaynak sayfaları belirt.

PDF Bağlamı:
{context}

Kullanıcı Sorusu:
{question}

Cevap:
"""

    return ask_gemini(prompt)


def summarize_chunks(chunks, summary_type):
    if summary_type == "Kısa Özet":
        instruction = "PDF içeriğini 8-10 cümleyle kısa özetle."
    elif summary_type == "Sınavlık Özet":
        instruction = "PDF içeriğini sınava çalışacak öğrenci için maddeler halinde özetle. Mutlaka bilinmesi gereken kavramları vurgula."
    else:
        instruction = "PDF içeriğini başlık başlık detaylı ama anlaşılır şekilde özetle."

    batch_size = 5
    partial_summaries = []

    progress = st.progress(0)
    total_batches = (len(chunks) + batch_size - 1) // batch_size

    for batch_index in range(total_batches):
        start = batch_index * batch_size
        end = start + batch_size
        batch = chunks[start:end]

        batch_text = ""

        for chunk in batch:
            batch_text += f"\n\n[Sayfa {chunk['page']} - {chunk.get('source', 'Bilinmiyor')}]\n{chunk['text']}"

        prompt = f"""
Aşağıdaki PDF parçalarını Türkçe olarak özetle.

Özetleme türü:
{instruction}

PDF Parçaları:
{batch_text}

Özet:
"""

        summary = ask_gemini(prompt)
        partial_summaries.append(summary)

        progress.progress((batch_index + 1) / total_batches)

    progress.empty()

    combined_summary = "\n\n".join(partial_summaries)

    final_prompt = f"""
Aşağıda bir PDF'in parça parça çıkarılmış özetleri var.
Bunları tek, temiz, tekrar etmeyen ve düzenli bir final özete dönüştür.

Özetleme türü:
{instruction}

Parça Özetleri:
{combined_summary}

Final Özet:
"""

    return ask_gemini(final_prompt)


def extract_key_concepts(chunks):
    selected_chunks = chunks[:20]

    text = ""

    for chunk in selected_chunks:
        text += f"\n\n[Sayfa {chunk['page']} - {chunk.get('source', 'Bilinmiyor')}]\n{chunk['text']}"

    prompt = f"""
Aşağıdaki PDF içeriğine göre anahtar kavramları çıkar.

Her kavram için:
- Kavram adı
- Kısa açıklama
- Geçtiği sayfa numarası

Cevabı Türkçe ve tabloya benzer düzenli formatta ver.

PDF İçeriği:
{text}
"""

    return ask_gemini(prompt)