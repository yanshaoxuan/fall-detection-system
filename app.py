import streamlit as st
import time

st.set_page_config(page_title="摔倒检测系统", layout="wide")

st.title("🚨 AI摔倒检测系统")
st.markdown("基于YOLOv7的实时摔倒检测与报警系统")

# 侧边栏
with st.sidebar:
    st.header("控制面板")
    if st.button("开始检测", type="primary"):
        st.session_state.detecting = True
    
    if st.button("停止检测"):
        st.session_state.detecting = False
    
    st.info("用户名: yanshaoxuan")
    st.info("状态: 等待启动")

# 主界面
col1, col2 = st.columns([3, 1])

with col1:
    st.subheader("实时视频流")
    
    # 视频源选择
    source = st.radio("视频源", ["摄像头", "上传视频", "示例视频"])
    
    if source == "上传视频":
        uploaded_file = st.file_uploader("上传视频文件", type=['mp4', 'avi'])
        if uploaded_file:
            st.video(uploaded_file)
    
    # 模拟检测按钮
    if st.button("模拟摔倒检测", type="secondary"):
        with st.spinner("检测中..."):
            time.sleep(1)
            st.error("⚠️ 检测到摔倒！")
            st.balloons()
            st.audio("https://assets.mixkit.co/sfx/download/mixkit-alarm-digital-clock-beep-989.mp3")

with col2:
    st.subheader("系统状态")
    st.metric("摔倒次数", "0")
    st.metric("运行时间", "0:00")
    st.metric("CPU使用", "30%")
    
    st.subheader("历史记录")
    st.info("暂无记录")

st.markdown("---")
st.caption("© 2024 摔倒检测系统 | 用户: yanshaoxuan")
