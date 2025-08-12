import streamlit as st
from streamlit_drawable_canvas import st_canvas
from PIL import Image
import numpy as np
import io

from ocr.trocr_model import recognize_handwriting
from nlp.sentence_analyzer import analyze_text

st.set_page_config(page_title="Handwriting Recognition & NLP", layout="wide")

st.title("🖌️ Handwriting Recognition & NLP Analyzer")

# Canvas config
canvas_result = st_canvas(
    fill_color="rgba(0, 0, 0, 0)",  # Transparent fill
    stroke_width=4,
    stroke_color="#000000",
    background_color="#FFFFFF",
    height=300,
    width=600,
    drawing_mode="freedraw",
    key="canvas",
)

if canvas_result.image_data is not None:
    img = Image.fromarray(np.uint8(canvas_result.image_data)).convert("RGB")

    if st.button("Analyze Handwriting"):
        with st.spinner("Running OCR and NLP..."):
            # Save image to bytes buffer
            buf = io.BytesIO()
            img.save(buf, format="PNG")
            buf.seek(0)

            # Run OCR
            text = recognize_handwriting(buf)
            st.subheader("📝 Recognized Text")
            st.write(text)

            # Run NLP analysis
            sentences = analyze_text(text)
            st.subheader("📊 Sentence Analysis")

            for i, s in enumerate(sentences, 1):
                st.markdown(f"**{i}. [{s['type']}]** {s['sentence']}")
                if s['grammar_issues']:
                    issues_md = "\n".join(
                        f"- {issue['message']} (Suggestions: {issue['replacements']})"
                        for issue in s['grammar_issues']
                    )
                    st.markdown(f"    - Grammar/Spelling Issues:\n{issues_md}")
                else:
                    st.markdown("    - No issues found.")
