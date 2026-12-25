
import pandas as pd
import streamlit as st

from modules.advanced_prompting import advanced_prompt
from modules.prompt_explainer import explain_prompt
from modules.prompt_quality_scorer import score_prompt
from modules.prompt_generator import generate_prompt
from modules.prompt_tester import test_prompt
from modules.prompt_optimizer import optimize_prompt
from modules.response_evaluator import evaluate_response
from modules.prompt_comparator import compare_prompts
from database.db import (
    create_table,
    save_history,
    get_history,
    search_history,
    delete_history
)

def is_successful_result(result):

    if not result:
        return False

    error_markers = [
        "Error:",
        "Error generating response:",
        "Prompt A failed:",
        "Prompt B failed:"
    ]

    return not any(
        marker in result
        for marker in error_markers
    )


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="PromptOps AI",
    page_icon="🤖",
    layout="wide"
)

# Initialize database
create_table()


# ==========================================
# APPLICATION HEADER
# ==========================================

st.markdown(
    """
    <div style="
        background-color:#EAF2FF;
        padding:25px;
        border-radius:12px;
        border-left:5px solid #174EA6;
    ">
        <h1 style="color:#174EA6; margin:0;">
            🤖 PromptOps AI
        </h1>
        <p style="color:#444; font-size:17px; margin-bottom:0;">
            Intelligent Prompt Testing, Optimization & Evaluation Platform
        </p>
    </div>
    """,
    unsafe_allow_html=True
)

st.write("")



# ==========================================
# SIDEBAR NAVIGATION
# ==========================================

st.sidebar.title("🤖 PromptOps AI")
st.sidebar.markdown("---")
st.sidebar.subheader("Navigation")

features = [
    "Home",
    "Prompt Generator",
    "Prompt Tester",
    "Advanced Prompting",
    "Prompt Optimizer",
    "Response Evaluator",
    "Prompt Comparator",
    "Prompt Quality Scorer",
    "Prompt Explainer",
    "Prompt History"
]

menu = st.sidebar.radio(
    "Choose a Feature",
    features
)

st.sidebar.markdown("---")
st.sidebar.caption("Powered by Google Gemini")



# ==========================================
# HOME DASHBOARD
# ==========================================

if menu == "Home":

    st.header("Welcome to Your AI Workspace 👋")

    st.write(
        "Create better prompts, experiment with prompting techniques, "
        "and evaluate AI-generated responses using PromptOps AI."
    )

    st.divider()

    st.subheader("📌 Project Overview")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("AI Features", "9")

    with col2:
        st.metric("Advanced Prompting Techniques", "6")

    with col3:
        st.metric("AI Model", "Gemini")

    st.divider()

    st.subheader("🚀 Explore Features")

    col1, col2 = st.columns(2)

    with col1:
        st.info(
            "**✨ Prompt Generator**\n\n"
            "Generate clear and effective AI prompts."
        )

        st.info(
            "**🧪 Prompt Tester**\n\n"
            "Experiment with zero-shot, one-shot and few-shot prompting."
        )

        st.info(
            "**🚀 Prompt Optimizer**\n\n"
            "Improve your existing prompts."
        )

    with col2:
        st.info(
            "**📊 Response Evaluator**\n\n"
            "Evaluate AI responses using different criteria."
        )

        st.info(
            "**⚖️ Prompt Comparator**\n\n"
            "Compare two prompts and their AI-generated responses."
        )

    st.divider()

    st.caption(
        "PromptOps AI | Intelligent Prompt Testing, "
        "Optimization & Evaluation Platform"
    )


# ==========================================
# PROMPT GENERATOR
# ==========================================

elif menu == "Prompt Generator":

    st.header("✨ Smart Prompt Generator")

    st.write("Generate effective prompts using AI.")

    task = st.text_area(
        "What task should the AI perform?",
        placeholder="Example: Explain Artificial Intelligence"
    )

    role = st.text_input(
        "Define the AI role",
        placeholder="Example: Experienced Data Science Teacher"
    )

    tone = st.selectbox(
        "Select the tone",
        [
            "Beginner-friendly",
            "Professional",
            "Friendly",
            "Technical"
        ]
    )

    output_format = st.selectbox(
        "Select output format",
        [
            "Step-by-step explanation",
            "Bullet points",
            "Paragraph",
            "Table"
        ]
    )

    if st.button("Generate Prompt", type="primary"):

        with st.spinner("Generating your prompt..."):

            result = generate_prompt(
                task,
                role,
                tone,
                output_format
            )

        st.subheader("Generated Prompt")
        st.write(result)

        if is_successful_result(result):
            save_history(
    "Prompt Generator",
    f"""
Task: {task}

AI Role: {role}

Tone: {tone}

Output Format: {output_format}
""",
    result
)

            st.success("Prompt saved to history!")


# ==========================================
# PROMPT TESTER
# ==========================================

elif menu == "Prompt Tester":

    st.header("🧪 Prompt Tester")

    st.write(
        "Test different prompting techniques and compare their responses."
    )

    task = st.text_area(
        "Enter your task",
        placeholder="Example: Classify this customer review."
    )

    technique = st.selectbox(
        "Choose Prompting Technique",
        [
            "zero-shot",
            "one-shot",
            "few-shot"
        ]
    )

    if st.button("Test Prompt", type="primary"):

        with st.spinner("Testing your prompt..."):

            result = test_prompt(task, technique)

        st.subheader("AI Response")
        st.write(result)

        if is_successful_result(result):
            save_history(
    "Prompt Tester",
    f"""
Task: {task}

Prompting Technique: {technique}
""",
    result
)
                

            st.success("Test result saved to history!")


# ==========================================
# ADVANCED PROMPTING
# ==========================================

elif menu == "Advanced Prompting":

    st.header("🧠 Advanced Prompt Engineering")

    st.write(
        "Generate better AI responses using advanced prompting techniques."
    )

    task = st.text_area(
        "Enter your task or question",
        placeholder="Example: Explain Machine Learning.",
        height=150
    )

    technique = st.selectbox(
        "Choose Prompting Technique",
        [
            "Role-based",
            "Structured Output",
            "Step-by-Step",
            "Beginner-Friendly",
            "Example-Based",
            "Detailed Explanation"
        ]
    )

    role = ""
    output_format = ""

    if technique == "Role-based":

        role = st.text_input(
            "Define AI Role",
            placeholder="Example: Experienced Python Developer"
        )

    elif technique == "Structured Output":

        output_format = st.selectbox(
            "Choose Output Format",
            [
                "JSON",
                "Bullet Points",
                "Table",
                "Numbered List"
            ]
        )

    if st.button("Generate Advanced Response", type="primary"):

        if not task.strip():

            st.warning("Please enter a task.")

        else:

            with st.spinner("Generating advanced AI response..."):

                result = advanced_prompt(
                    task,
                    technique,
                    role,
                    output_format
                )

            st.subheader("🤖 AI Generated Response")

            st.markdown(result)

            if is_successful_result(result):

                save_history(
                    "Advanced Prompting",
                    f"""
Task: {task}

Technique: {technique}

Role: {role}

Output Format: {output_format}
""",
                    result
                )

                st.success("Advanced prompting result saved to history!")


# ==========================================
# PROMPT OPTIMIZER
# ==========================================

elif menu == "Prompt Optimizer":

    st.header("🚀 Prompt Optimizer")

    st.write(
        "Improve your existing prompts with better instructions and clarity."
    )

    original_prompt = st.text_area(
        "Enter your original prompt",
        placeholder="Example: Explain Python."
    )

    if st.button("Optimize Prompt", type="primary"):

        with st.spinner("Optimizing your prompt..."):

            result = optimize_prompt(original_prompt)

        st.subheader("Optimized Result")
        st.write(result)

        if is_successful_result(result):
            save_history(
    "Prompt Optimizer",
    f"""
Original Prompt:
{original_prompt}
""",
    result
)

            st.success("Optimized prompt saved to history!")


# ==========================================
# RESPONSE EVALUATOR
# ==========================================

elif menu == "Response Evaluator":

    st.header("📊 AI Response Evaluator")

    st.write(
        "Evaluate AI-generated responses using multiple quality criteria."
    )

    task = st.text_area(
        "Enter the original task",
        placeholder="Example: Explain Machine Learning to a beginner."
    )

    response = st.text_area(
        "Enter the AI response",
        placeholder="Paste the AI-generated answer here."
    )

    if st.button("Evaluate Response", type="primary"):

        with st.spinner("Evaluating AI response..."):

            result = evaluate_response(task, response)

        st.subheader("Evaluation Result")
        st.write(result)

        if is_successful_result(result):
            save_history(
    "Response Evaluator",
    f"""
Original Task:
{task}

AI Response Being Evaluated:
{response}
""",
    result
)

            st.success("Evaluation saved to history!")


# ==========================================
# PROMPT COMPARATOR
# ==========================================

elif menu == "Prompt Comparator":

    st.header("⚖️ Prompt Comparator")

    st.write(
        "Compare two prompts and their AI-generated responses."
    )

    prompt_a = st.text_area(
        "Enter Prompt A",
        placeholder="Example: Explain Machine Learning."
    )

    prompt_b = st.text_area(
        "Enter Prompt B",
        placeholder=(
            "Example: Explain Machine Learning to a beginner "
            "with real-world examples."
        )
    )

    if st.button("Compare Prompts", type="primary"):

        with st.spinner("Comparing prompts..."):

            result = compare_prompts(
                prompt_a,
                prompt_b
            )

        st.subheader("Comparison Result")
        st.write(result)

        if is_successful_result(result):
            save_history(
    "Prompt Comparator",
    f"""
Prompt A:
{prompt_a}

Prompt B:
{prompt_b}
""",
    result
)

            st.success("Comparison saved to history!")

# ==========================================
# PROMPT QUALITY SCORER
# ==========================================

elif menu == "Prompt Quality Scorer":

    st.header("🎯 Prompt Quality Scorer")

    st.write(
        "Evaluate your prompt's quality before using it with an AI model."
    )

    prompt = st.text_area(
        "Enter your prompt",
        placeholder="Example: Explain Python.",
        height=180
    )

    if st.button("Evaluate Prompt Quality", type="primary"):

        if not prompt.strip():

            st.warning("Please enter a prompt.")

        else:

            with st.spinner("Evaluating prompt quality..."):

                result = score_prompt(prompt)

            st.subheader("Prompt Quality Evaluation")

            st.markdown(result)

            if is_successful_result(result):

                save_history(
                    "Prompt Quality Scorer",
                    prompt,
                    result
                )

                st.success("Evaluation saved to history!")

# ==========================================
# PROMPT EXPLAINER
# ==========================================

elif menu == "Prompt Explainer":

    st.header("💡 Prompt Explainer")

    st.write(
        "Understand how your prompt works and which prompting techniques it uses."
    )

    prompt = st.text_area(
        "Enter your prompt",
        placeholder="Example: Act as a Python teacher. Explain Python loops to beginners.",
        height=180
    )

    if st.button("Explain Prompt", type="primary"):

        if not prompt.strip():

            st.warning("Please enter a prompt.")

        else:

            with st.spinner("Analyzing your prompt..."):

                result = explain_prompt(prompt)

            st.subheader("Prompt Explanation")

            st.markdown(result)

            if is_successful_result(result):

                save_history(
                    "Prompt Explainer",
                    prompt,
                    result
                )

                st.success("Explanation saved to history!")



# ==========================================
# PROMPT HISTORY
# ==========================================


elif menu == "Prompt History":

    st.header("📚 Prompt History")

    st.write(
        "Search, filter and explore your previously saved AI interactions."
    )

    search_text = st.text_input(
        "🔍 Search History",
        placeholder="Search for a task, prompt or AI response..."
    )

    feature = st.selectbox(
        "Filter by Feature",
        [
            "All",
            "Prompt Generator",
            "Prompt Tester",
            "Advanced Prompting",
            "Prompt Optimizer",
            "Response Evaluator",
            "Prompt Comparator"
        ]
    )

    # Get filtered records FIRST
    records = search_history(search_text, feature)

    # Display matching record count
    st.metric("Matching Records", len(records))

    # CSV Export
    if records:

        df = pd.DataFrame(
            records,
            columns=[
                "ID",
                "Feature",
                "Input",
                "Output",
                "Created At"
            ]
        )

        csv_data = df.to_csv(index=False).encode("utf-8")

        st.download_button(
            label="📥 Download History as CSV",
            data=csv_data,
            file_name="promptops_history.csv",
            mime="text/csv"
        )

    st.divider()

    # Display history
    if records:
      for record in records:

        record_id, feature_name, input_text, output_text, created_at = record

        with st.expander(f"{feature_name} | {created_at} | ID: {record_id}"):

            st.markdown("**Input:**")
            st.text(input_text)

            st.markdown("**Output:**")
            st.write(output_text)

            if st.button("🗑️ Delete Record", key=f"delete_{record_id}"):

                delete_history(record_id)

                st.success("Record deleted successfully!")

                st.rerun()

else:
    st.info("No matching history records found.")
               



    # ==========================================
    # PROMPTOPS AI WORKFLOW
    # ==========================================

    st.divider()

    st.subheader("🔄 How PromptOps AI Works")

    st.write(
        "Follow the workflow to create and improve AI prompts."
    )

    step1, step2, step3, step4 = st.columns(4)

    with step1:
        with st.container(border=True):
            st.subheader("1️⃣ Generate")
            st.write(
                "Create clear prompts based on your task."
            )

    with step2:
        with st.container(border=True):
            st.subheader("2️⃣ Test")
            st.write(
                "Experiment with zero-shot, one-shot and few-shot techniques."
            )

    with step3:
        with st.container(border=True):
            st.subheader("3️⃣ Optimize")
            st.write(
                "Improve prompt clarity and effectiveness."
            )

    with step4:
        with st.container(border=True):
            st.subheader("4️⃣ Evaluate")
            st.write(
                "Compare and evaluate AI-generated responses."
            )


# ==========================================
# FOOTER
# ==========================================

st.markdown("---")

st.caption(
    "© 2026 PromptOps AI | Built with Python, Streamlit and Google Gemini"
)
