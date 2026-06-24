import os
import sys
import subprocess

# ==============================
# Task3 图像信号处理系统统一运行入口
#
# 功能：
# 按顺序执行 Task3 的全部实验脚本：
# 1. 读取图像并转换为灰度图
# 2. 进行傅里叶变换并生成频谱图
# 3. 低通滤波
# 4. 高通滤波
# 5. 生成 final_results 汇总结果
#
# 运行方式：
# python task3_image_signal\main.py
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
        "task3_01_read_gray.py",
        "task3_02_fourier_spectrum.py",
        "task3_03_lowpass.py",
        "task3_04_highpass.py",
        "task3_final_image_filter.py"
    ]

    print("Task3 图像信号处理系统：统一运行入口")
    print("Task3 目录：", task_dir)
    print("Scripts 目录：", scripts_dir)
    print()

    for script_name in scripts:
        script_path = os.path.join(scripts_dir, script_name)

        if not os.path.exists(script_path):
            raise FileNotFoundError(f"脚本不存在：{script_path}")

        run_script(script_path)

    print("Task3 全部步骤运行完成。")
    print("结果目录：", os.path.join(task_dir, "results"))


if __name__ == "__main__":
    main()