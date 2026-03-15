import streamlit as st
from agent.sms_agent import SmsAgent
from rag.document_loader import load_document
from rag.text_splitter import split_docs
from rag.vector_store import add_docs
import os

if "agent" not in st.session_state:
    st.session_state.agent = SmsAgent()

if "messages" not in st.session_state:
    st.session_state.messages = []

st.set_page_config(
    page_title="智能短信查询助手",
    page_icon="📱",
    layout="wide"
)

st.markdown("""
<style>
    .stChatMessage {
        border-radius: 15px;
        padding: 10px;
        margin-bottom: 10px;
    }
    .stChatInputContainer {
        padding: 20px;
    }
    div[data-testid="stExpander"] {
        background-color: #f8f9fa;
        border-radius: 10px;
        padding: 10px;
    }
</style>
""", unsafe_allow_html=True)

st.title("💬 智能短信查询助手")
st.caption("📱 查询短信发送状态 | 🤖 智能问答 | 📚 知识库支持")

col1, col2 = st.columns([4, 1])

with col1:
    user_input = st.chat_input("输入手机号或您的问题...", key="input_field")

with col2:
    with st.expander("⚙️ 设置"):
        model_choice = st.selectbox(
            "选择模型",
            ["qwen-plus", "qwen-max"],
            index=0
        )
        if st.button("清空对话", type="secondary"):
            st.session_state.messages = []
            st.session_state.agent = SmsAgent()
            st.rerun()

if user_input:
    st.session_state.messages.append({"role": "user", "content": user_input})

    with st.spinner("🤔 思考中..."):
        response = st.session_state.agent.chat(user_input)

    st.session_state.messages.append({"role": "assistant", "content": response})

for message in st.session_state.messages:
    with st.chat_message(message["role"], avatar="👤" if message["role"] == "user" else "🤖"):
        st.write(message["content"])

with st.sidebar:
    st.markdown("### 📁 文档导入")
    st.markdown("上传文档到知识库")

    uploaded_file = st.file_uploader(
        "选择文件",
        type=["pdf", "doc", "docx"],
        help="支持 , pdf, doc, docx 格式"
    )

    if uploaded_file:
        try:
            os.makedirs("data", exist_ok=True)
            file_path = f"data/{uploaded_file.name}"

            with open(file_path, "wb") as f:
                f.write(uploaded_file.getbuffer())

            with st.spinner("处理文档中..."):
                docs = load_document(file_path)
                chunks = split_docs(docs)
                add_docs(chunks)

            st.success("✅ 文档导入成功！")
            st.session_state.messages.append({
                "role": "assistant",
                "content": f"文档《{uploaded_file.name}》已成功导入知识库，现在可以基于文档内容回答问题了。"
            })
        except Exception as e:
            st.error(f"❌ 导入失败：{str(e)}")

    st.divider()

    st.markdown("### 💡 使用提示")
    st.info("""
    **查询短信**：
    - 直接输入 11 位手机号
    - 例如：13800138000

    **普通聊天**：
    - 随意提问，我会友好回应

    **文档问答**：
    - 先上传相关文档
    - 然后基于文档提问
    """)
