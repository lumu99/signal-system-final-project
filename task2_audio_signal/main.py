import os
import sys
import subprocess

# ==============================
# Task2 音频信号处理系统统一运行入口
#
# 功能：
# 按顺序执行 Task2 的全部实验脚本：
# 1. 读取音频并绘制波形图和频谱图
# 2. 添加白噪声
# 3. 频域阈值降噪
# 4. 低通滤波
# 5. 带通滤波
# 6. 高通滤波
# 7. 生成音频处理 Demo GIF
#
# 运行方式：
# python task2_audio_signal\main.py
# ==============================


def run_script(script_path):
    """
    使用当前 Python 解释器运行指定脚本。
    如果某一步运行失败，程序会停止，便于定位错误。
    """
    print("=" * 80)
    print(f"开始运行：{script_path}")
    print("=" * 80)

    subprocess.run(
        [sys.executable, script_path],
        check=True
    )

    print("=" * 80)
    print(f"运行完成：{script_path}")
    print("=" * 80)
    print()


def main():
    task_dir = os.path.dirname(os.path.abspath(__file__))
    scripts_dir = os.path.join(task_dir, "scripts")

    scripts = [
        "task2_01_read_audio.py",
        "task2_02_add_noise.py",
        "task2_03_denoise.py",
        "task2_04_lowpass.py",
        "task2_05_bandpass.py",
        "task2_06_highpass.py",
        "task2_07_make_demo_gif.py"
    ]

    print("Task2 音频信号处理系统：统一运行入口")
    print("Task2 目录：", task_dir)
    print("Scripts 目录：", scripts_dir)
    print()

    for script_name in scripts:
        script_path = os.path.join(scripts_dir, script_name)

        if not os.path.exists(script_path):
            raise FileNotFoundError(f"脚本不存在：{script_path}")

        run_script(script_path)

    print("Task2 全部步骤运行完成。")
    print("结果目录：", os.path.join(task_dir, "results"))


if __name__ == "__main__":
    main()