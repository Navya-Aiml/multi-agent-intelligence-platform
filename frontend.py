import streamlit as st
import requests

st.set_page_config(
    page_title="AI Intelligence Platform",
    page_icon="🧠",
    layout="wide"
)

st.sidebar.title("🧠 AI Intelligence")
st.sidebar.subheader("📄 Upload Documents")

uploaded_files = st.sidebar.file_uploader(
    "Upload PDFs",
    type=["pdf"],
    accept_multiple_files=True
)

if st.sidebar.button("📥 Index PDFs"):
    if uploaded_files:

        try:
            with st.sidebar.spinner("Processing PDFs..."):

                files_data = [
                    ("files", (file.name, file.getvalue(), "application/pdf"))
                    for file in uploaded_files
                ]

                response = requests.post(
                    "http://127.0.0.1:8000/upload",
                    files=files_data,
                    timeout=None
                )

            if response.status_code == 200:
                result = response.json()
                st.sidebar.success(result["message"])
                st.sidebar.write("Files:", result.get("files_uploaded", 0))
                st.sidebar.write("Chunks:", result.get("chunks_created", 0))
            else:
                st.sidebar.error(response.text)

        except Exception as e:
            st.sidebar.error(f"Upload error: {e}")

    else:
        st.sidebar.warning("Please select PDF files.")

st.sidebar.markdown("---")
st.sidebar.caption("Powered by RAG & Multi-Agent AI")

st.title("Multi-Agent Intelligence Platform")
st.caption("Research • Analysis • Planning • AI-generated Reports")

question = st.text_area("Enter your research question", height=120)

if st.button("🚀 Generate Report", use_container_width=True):

    if question.strip():

        try:
            with st.spinner("AI Agents are processing..."):

                response = requests.post(
                    "http://127.0.0.1:8000/ask",
                    json={"question": question},
                    timeout=300
                )

            if response.status_code == 200:

                data = response.json()

                st.success("Report Generated!")

                st.subheader("📝 AI Answer")
                st.write(data["conclusion"])

                research_text = "\n\n".join(data["research_findings"])

                analysis_text = "\n".join(data["analysis"])

                plan_text = "\n\n".join(
                    item["task"] + "\n" + item["content"]
                    for item in data["action_plan"]
                )

                report_text = f"""
# AI Intelligence Research Report

## Question
{question}

## AI Answer
{data["conclusion"]}

## Research Findings with Sources
{research_text}

## Analysis
{analysis_text}

## Action Plan
{plan_text}
"""

                st.download_button(
                    label="📥 Download Research Report",
                    data=report_text,
                    file_name="AI_Research_Report.md",
                    mime="text/markdown"
                )

                tab1, tab2, tab3 = st.tabs([
                    "🔍 Research Findings",
                    "📊 Analysis",
                    "📌 Action Plan"
                ])

                with tab1:
                    for item in data["research_findings"]:
                        st.write(item)

                with tab2:
                    for item in data["analysis"]:
                        st.write(item)

                with tab3:
                    for item in data["action_plan"]:
                        st.markdown(f"### {item['task']}")
                        st.write("Priority:", item.get("priority", "Medium"))
                        st.write(item["content"])
                        st.divider()

            else:
                st.error(f"API Error: {response.status_code}")

        except Exception as e:
            st.error(f"Connection error: {e}")

    else:
        st.warning("Please enter a question.")

st.divider()
st.caption("Multi-Agent AI Intelligence Platform | RAG-powered Research")