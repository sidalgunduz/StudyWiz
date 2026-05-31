import json
import re

from src.gemini_utils import ask_gemini


def select_representative_chunks(chunks, max_chunks=15):
    if len(chunks) <= max_chunks:
        return chunks

    step = len(chunks) / max_chunks
    selected = []

    for i in range(max_chunks):
        index = int(i * step)
        selected.append(chunks[index])

    return selected


def parse_json_from_gemini(text):
    try:
        return json.loads(text)
    except Exception:
        pass

    try:
        match = re.search(r"```json\s*(.*?)```", text, re.DOTALL)
        if match:
            return json.loads(match.group(1))
    except Exception:
        pass

    try:
        start = text.find("{")
        end = text.rfind("}") + 1

        if start != -1 and end != -1 and end > start:
            return json.loads(text[start:end])
    except Exception:
        pass

    return None


def generate_quiz_questions(chunks, question_type, difficulty, question_count, max_chunks):
    selected_chunks = select_representative_chunks(chunks, max_chunks=max_chunks)

    pdf_text = ""

    for chunk in selected_chunks:
        pdf_text += f"\n\n[Sayfa {chunk['page']} - {chunk.get('source', 'Bilinmiyor')}]\n{chunk['text']}"

    prompt = f"""
Sen StudyWiz adlı bir ders çalışma agentısın.

Görevin:
Yüklenen PDF ders notuna göre çözülebilir sınav soruları üretmek.

Kurallar:
- Sorular sadece verilen PDF içeriğine göre hazırlanmalı.
- PDF dışında bilgi kullanma.
- Sorular Türkçe olmalı.
- Zorluk seviyesi: {difficulty}
- Soru türü: {question_type}
- Soru sayısı: {question_count}
- Test sorularında 4 şık olmalı: A, B, C, D.
- Doğru-Yanlış sorularında sadece "Doğru" ve "Yanlış" seçenekleri olmalı.
- Karışık soru istenirse test ve doğru-yanlış sorularını dengeli karıştır.
- Her sorunun doğru cevabı ve kısa açıklaması olmalı.
- Açıklama PDF içeriğine dayanmalı.
- Cevabı sadece JSON formatında ver.
- JSON dışında hiçbir açıklama yazma.

JSON formatı tam olarak şu yapıda olmalı:

{{
  "questions": [
    {{
      "type": "test",
      "question": "Soru metni",
      "options": {{
        "A": "Birinci şık",
        "B": "İkinci şık",
        "C": "Üçüncü şık",
        "D": "Dördüncü şık"
      }},
      "correct_answer": "B",
      "explanation": "Kısa açıklama",
      "topic": "Konu adı"
    }}
  ]
}}

Doğru-Yanlış sorusu için options şu şekilde olmalı:

{{
  "Doğru": "Doğru",
  "Yanlış": "Yanlış"
}}

PDF İçeriği:
{pdf_text}
"""

    raw_response = ask_gemini(prompt)
    parsed = parse_json_from_gemini(raw_response)

    if parsed is None or "questions" not in parsed:
        return [], raw_response

    questions = parsed["questions"]
    cleaned_questions = []

    for q in questions:
        if "question" not in q or "options" not in q or "correct_answer" not in q:
            continue

        options = q.get("options", {})
        correct_answer = str(q.get("correct_answer", "")).strip()

        cleaned_questions.append({
            "type": q.get("type", "test"),
            "question": q.get("question", ""),
            "options": options,
            "correct_answer": correct_answer,
            "explanation": q.get("explanation", ""),
            "topic": q.get("topic", "")
        })

    return cleaned_questions[:question_count], raw_response