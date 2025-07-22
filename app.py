import streamlit as st
import os
import tempfile
from datetime import datetime

# 页面配置
st.set_page_config(page_title="物理实验自动分析平台", layout="centered")

st.title("🎓 物理实验视频分析平台")

# 上传视频
video_file = st.file_uploader("📤 上传实验视频 (MP4格式)", type=["mp4"])
if video_file:
    st.video(video_file)

    # 保存到临时文件
    with tempfile.NamedTemporaryFile(delete=False, suffix=".mp4") as tmp_file:
        tmp_file.write(video_file.read())
        video_path = tmp_file.name

    st.success("✅ 视频上传成功！")

    # 按钮触发分析
    if st.button("🚀 开始分析视频"):
        with st.spinner("正在进行目标检测和加速度分析..."):
            # 模拟调用YOLO识别和数据分析，这里你可以替换为你真实的函数
            result = {
                "视频路径": video_path,
                "检测目标": "小球",
                "计算加速度": "9.78 m/s²",
                "误差估计": "± 0.12 m/s²",
                "实验次数": 5,
                "实验结论": "本地重力加速度接近标准值，实验误差在允许范围内。",
                "时间": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            }

        # 显示结果
        st.subheader("📈 分析结果")
        for k, v in result.items():
            st.write(f"**{k}**: {v}")

        # （可选）生成简易报告文本
        st.subheader("📝 实验报告草稿")
        st.text_area("生成的报告内容", value=f"""
实验时间：{result['时间']}
检测目标：{result['检测目标']}
计算加速度：{result['计算加速度']}
误差范围：{result['误差估计']}
实验结论：{result['实验结论']}
        """, height=200)

        # 下载按钮（以后你可以扩展为 PDF 文件）
        st.download_button("📄 下载实验报告文本", data=f"""
实验报告（自动生成）：

实验视频路径：{result['视频路径']}
检测目标：{result['检测目标']}
计算加速度：{result['计算加速度']}
误差估计：{result['误差估计']}
实验次数：{result['实验次数']}

实验结论：
{result['实验结论']}
        """, file_name="实验报告.txt")