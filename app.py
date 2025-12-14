import streamlit as st
import gymnasium as gym
import highway_env

st.set_page_config(page_title="Micro V2X Intersection", layout="wide")

st.title("🚦 Micro V2X Intersection Dashboard")
st.markdown("**Status**: Environment Loading...")

# 侧边栏
with st.sidebar:
    st.header("Simulation Config")
    vehicles_count = st.slider("Number of Vehicles", 10, 50, 20)

# 简单的环境测试
if st.button("Run Simulation Test"):
    env = gym.make('intersection-v0', render_mode='rgb_array')
    env.configure({"vehicles_count": vehicles_count})
    env.reset()
    
    st.success(f"Environment Created! Action Space: {env.action_space}")
    
    # 这里未来会放渲染的视频或图像
    st.info("Simulation engine is ready. Visualization module under construction.")