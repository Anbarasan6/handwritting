from ocr.trocr_model import recognize_handwriting
from nlp.sentence_analyzer import analyze_text

image_path = "output/handwriting_sample.png"

# Step 1: OCR text extraction
text = recognize_handwriting(image_path)
print("\n📝 Recognized Text:\n", text)

# Step 2: NLP sentence analysis with grammar check
sentences = analyze_text(text)
print("\n📊 Sentence Analysis:")
for i, s in enumerate(sentences, 1):
    print(f"{i}. [{s['type']}] {s['sentence']}")
    if s['grammar_issues']:
        print("   Grammar/Spelling Issues:")
        for issue in s['grammar_issues']:
            print(f"    - {issue['message']} (Suggestions: {issue['replacements']})")
    else:
        print("   No issues found.")
