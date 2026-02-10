import streamlit as st
from llm import explain_code_mock

st.set_page_config(page_title="DSA Interview Helper", layout="wide")

st.title("🧠 DSA Interview Helper")
st.caption("Analyze your DSA solution like an interviewer.")

code_input = st.text_area(
    "Paste your DSA code:",
    height=320,
    placeholder="Paste Python / Java / C++ DSA code here..."
)

if st.button("Analyze Code"):
    (
        pattern,
        concept,
        complexity,
        edge_cases,
        steps,
        dry_run,
        interview_tips,
        score,
        improvements,
        corrections
    ) = explain_code_mock(code_input)

    st.success(f"Detected Algorithm Pattern: **{pattern}**")

    st.markdown("## 📘 Concept Explanation")
    st.markdown(concept)

    st.markdown("## ⏱ Time & Space Complexity")
    st.markdown(complexity)

    st.markdown("## ⚠️ Edge Cases")
    for e in edge_cases:
        st.write("•", e)

    st.markdown("## 🔍 Step-by-Step Execution")
    for i, step in enumerate(steps, 1):
        st.markdown(f"**Step {i}:** {step}")

    st.markdown("## 📊 Dry Run (Iteration-wise)")
    st.table(dry_run)

    st.markdown("## 🎯 Interview Tips")
    for tip in interview_tips:
        st.write("•", tip)

    st.markdown("## 🛠 Code Review & Improvements")
    st.metric("Interview Readiness Score (out of 10)", score)

    st.markdown("### Suggested Improvements")
    for imp in improvements:
        st.write("•", imp)

    if corrections:
        st.markdown("### ❗ Corrections Needed")
        for c in corrections:
            st.write("•", c)
    else:
        st.markdown("### ✅ No Corrections Needed")
