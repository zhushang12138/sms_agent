import streamlit as st
from agent.sms_agent import SmsAgent
from rag.document_loader import load_document
from rag.text_splitter import split_docs
from rag.vector_store import add_docs

agent = SmsAgent()

st.title("短信查询 Agent")

tab1, tab2, tab3 = st.tabs(["对话", "文档导入", "模型切换"])

with tab1:

    user_input = st.text_input("请输入问题")

    if st.button("发送"):

        with st.spinner("处理中..."):

            response = agent.chat(user_input)

        st.write(response)

with tab2:

    file = st.file_uploader("上传文档")

    if file:

        path = f"data/{file.name}"

        with open(path, "wb") as f:
            f.write(file.getbuffer())

        docs = load_document(path)

        chunks = split_docs(docs)

        add_docs(chunks)

        st.success("文档导入成功")

with tab3:

    st.selectbox("选择模型", ["qwen-plus", "qwen-max"])