import streamlit as st
import google.generativeai as genai
from datetime import datetime


# Page configuration for cute + minimalist style
st.set_page_config(
    page_title="爆款文案生成器",
    page_icon="✨",
    layout="centered",
    initial_sidebar_state="expanded"
)

# Custom CSS for cute + minimalist style
st.markdown("""
    <style>
    .main {
        padding: 2rem 1rem;
    }
    .stButton>button {
        width: 100%;
        background: linear-gradient(90deg, #FF6B9D 0%, #C44569 100%);
        color: white;
        font-weight: bold;
        font-size: 1.1rem;
        padding: 0.75rem 1.5rem;
        border-radius: 25px;
        border: none;
        transition: all 0.3s ease;
    }
    .stButton>button:hover {
        transform: translateY(-2px);
        box-shadow: 0 5px 15px rgba(255, 107, 157, 0.4);
    }
    h1 {
        text-align: center;
        color: #2C3E50;
        margin-bottom: 2rem;
    }
    .stTextInput>div>div>input {
        border-radius: 15px;
    }
    .stSelectbox>div>div>select {
        border-radius: 15px;
    }
    </style>
""", unsafe_allow_html=True)

# Title
st.title("✨ 爆款文案生成器")

# Sidebar for API Key
with st.sidebar:
    st.header("🔑 API 设置")
    api_key = st.text_input(
        "请输入您的 Google Gemini API Key",
        type="password",
        help="在侧边栏输入您的 API Key 以使用此应用"
    )

# Main Interface
st.markdown("---")

# Topic input
topic = st.text_input(
    "📝 你想写什么主题？",
    placeholder="例如：一杯美味的咖啡",
    help="输入你想要创作文案的主题"
)

# Style dropdown
style_options = ["幽默毒舌", "专业干货", "感性走心", "时尚潮流", "美食探店", "旅行分享"]
style = st.selectbox(
    "🎨 选择文案风格",
    style_options,
    help="选择你想要的文案风格"
)

st.markdown("---")

# Generate button
generate_button = st.button("🚀 生成文案", type="primary", use_container_width=True)

# Functionality
if generate_button:
    # Check if API key is provided
    if not api_key:
        st.warning("⚠️ 请先在侧边栏输入您的 API Key！")
    elif not topic:
        st.warning("⚠️ 请输入您想要创作的主题！")
    else:
        try:
            # Configure Gemini API
            genai.configure(api_key=api_key)
            
            # Create model instance
            model = genai.GenerativeModel('gemini-pro')
            
            # Construct prompt
            prompt = f"""请你扮演一个资深的小红书博主。请根据主题 '{topic}'，用 '{style}' 的风格，研究当前时间的小红书流行趋势，写一篇吸引人的爆款文案。要包含 Emoji 表情和 Hashtag。"""
            
            # Show loading indicator
            with st.spinner("✨ AI 正在为你创作爆款文案，请稍候..."):
                # Generate response
                response = model.generate_content(prompt)
                
                # Display the result
                st.markdown("---")
                st.markdown("### 📄 生成的文案：")
                st.markdown("")
                st.markdown(response.text)
                
                # Success message
                st.success("✅ 文案生成成功！")
                
        except Exception as e:
            st.error(f"❌ 生成文案时出错：{str(e)}")
            st.info("💡 请检查您的 API Key 是否正确，或网络连接是否正常。")

# Footer
st.markdown("---")
st.markdown(
    "<div style='text-align: center; color: #7F8C8D; padding: 1rem;'>"
    "💝 用 AI 的力量，创作属于你的爆款文案"
    "</div>",
    unsafe_allow_html=True
)

