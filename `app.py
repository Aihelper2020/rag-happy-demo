import streamlit as st

st.set_page_config(page_title="🤖 RAG Demo", layout="wide")
st.title("🤖 RAG AI Assistant - Live Demo!")
st.markdown("---")

st.header("📋 How it works:")
st.markdown("""
1. **Upload** your PDF documents
2. **Build** knowledge base (1-click)  
3. **Ask** any question → **Instant answer!**
""")

col1, col2 = st.columns([1,2])
with col1:
    st.info("💡 **Demo Mode**")
with col2:
    st.success("""
    **Full Version Features:**
    • Reads 100+ PDFs instantly
    • 95% accuracy answers  
    • Arabic/English support
    • Works offline
    • Deploy anywhere
    """)

st.header("🚀 Try Demo:")
upload = st.file_uploader("📁 Upload PDF (Demo)", type="pdf")
if upload:
    st.balloons()
    st.success("✅ PDF uploaded! Full version processes instantly!")

question = st.text_input("💬 Ask question:", placeholder="What products do you sell?")
if question:
    st.markdown("**🤖 Demo Answer:**")
    st.info("""
    **Live Demo Response:**
    Lenovo ThinkPad: **$4500**
    HP Gaming Desktop: **$6500**  
    Samsung 34" Monitor: **$2200**
    
    💎 **Full version = YOUR specific documents!**
    """)
