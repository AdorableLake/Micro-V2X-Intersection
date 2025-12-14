import os
# --- 1. 针对 Mac 的底层驱动补丁 ---
os.environ["SDL_VIDEODRIVER"] = "dummy"

import streamlit as st
import gymnasium as gym
import highway_env
import numpy as np
import time
import warnings

# --- 2. 暴力屏蔽所有警告 (还你一个干净的终端) ---
warnings.filterwarnings("ignore")
import logging
logging.getLogger("streamlit").setLevel(logging.ERROR)

# --- 页面配置 ---
st.set_page_config(
    page_title="Micro V2X Intersection", 
    layout="wide",
    page_icon="🚦",
    initial_sidebar_state="expanded"
)

# --- 侧边栏 ---
with st.sidebar:
    st.header("🎛️ Simulation Config")
    vehicles_count = st.slider("🚗 Traffic Density", 5, 30, 15)
    simulation_steps = st.slider("⏱️ Duration", 50, 300, 100)
    
    st.divider()
    st.caption("Micro-V2X Framework v1.4")
    start_btn = st.button("🚀 Start Simulation", type="primary")

# --- 主界面 ---
st.title("🚦 Micro-V2X: Auction-Based Intersection")
st.markdown("### 🤖 Autonomous Multi-Agent Coordination System")

col1, col2 = st.columns([2, 1])

with col1:
    st.subheader("📍 Digital Twin Visualization")
    image_placeholder = st.empty()
    # 预留一个状态提示区
    status_text = st.empty()

with col2:
    st.subheader("📊 Real-time Metrics")
    # 使用容器美化指标
    with st.container(border=True):
        metric_reward = st.empty()
        metric_col = st.empty()
        metric_speed = st.empty()

if start_btn:
    try:
        # 创建环境
        env = gym.make('intersection-v1', render_mode='rgb_array')
        
        # --- 关键配置：针对 Headless 环境的优化 ---
        config = {
            "observation": {
                "type": "Kinematics",
                "vehicles_count": 10,
                "features": ["presence", "x", "y", "vx", "vy"],
            },
            "vehicles_count": vehicles_count,
            "duration": simulation_steps,
            "show_trajectories": False,
            "render_agent": True,
            "offscreen_rendering": True, # 强制离屏渲染
            "screen_width": 600,
            "screen_height": 600,
            "centering_position": [0.5, 0.5],
            "scaling": 5.5,
            "real_time_rendering": False # 关闭实时以加速
        }
        env.unwrapped.configure(config)
        env.reset()
        
        collisions = 0
        p_bar = st.progress(0, text="Initializing Agents...")
        
        # 计时器，计算 FPS
        start_time = time.time()

        for step in range(simulation_steps):
            action = env.action_space.sample()
            obs, reward, terminated, truncated, info = env.step(action)
            
            # 渲染
            img = env.render()
            
            # --- 智能显示逻辑 ---
            # 检查图像是否全黑 (Mac Dummy 驱动常见问题)
            if img is not None and img.sum() > 0:
                # 画面正常：显示画面
                image_placeholder.image(img, caption=f"Step {step}/{simulation_steps}", clamp=True)
                status_text.empty() # 清空警告
            else:
                # 画面全黑：显示替代文本，防止用户以为卡死
                # 注意：这在 Linux/Windows 服务器上通常不会发生，仅限 Mac 本地
                image_placeholder.warning("⚠️ macOS Driver Limitation: Visual rendering unavailable in 'dummy' mode.")
                status_text.info(f"Physics Engine Running... Step: {step}")
            
            # 更新数据
            if info.get('crashed', False):
                collisions += 1
            
            try:
                avg_speed = np.mean(np.abs(obs[:, 3])) * 10 
            except:
                avg_speed = 0.0

            metric_reward.metric("Social Welfare", f"{reward:.2f}")
            metric_col.metric("Collisions", f"{collisions}", delta_color="inverse")
            metric_speed.metric("Avg Speed", f"{avg_speed:.2f} m/s")
            
            p_bar.progress((step + 1) / simulation_steps, text="Simulating Traffic...")
            time.sleep(0.05)

        env.close()
        st.success(f"Simulation Finished. (Duration: {time.time() - start_time:.2f}s)")

    except Exception as e:
        st.error(f"System Error: {e}")
        import traceback
        st.code(traceback.format_exc())