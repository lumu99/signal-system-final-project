import os
import numpy as np
import matplotlib.pyplot as plt

# ==============================
# Task1 卷积实验
# Step 01：定义并绘制原始离散信号
# 输入：
# 1. 自定义离散信号 x[n]
# 2. 自定义离散系统 h[n]
#
# 输出：
# results/step01_signals/01_x_signal.png
# results/step01_signals/02_h_signal.png
# results/step01_signals/03_original_signals.png
# ==============================


def save_stem_plot(n, y, title, xlabel, ylabel, save_path):
    """
    保存单个离散序列图。
    """
    plt.figure(figsize=(7, 4))
    markerline, stemlines, baseline = plt.stem(n, y)
    plt.setp(markerline, markersize=6)
    plt.setp(stemlines, linewidth=1.5)
    plt.setp(baseline, linewidth=1)

    plt.title(title)
    plt.xlabel(xlabel)
    plt.ylabel(ylabel)
    plt.grid(True, linestyle="--", alpha=0.5)
    plt.tight_layout()
    plt.savefig(save_path, dpi=300)
    plt.close()


def save_two_signal_plot(n_x, x, n_h, h, save_path):
    """
    将 x[n] 和 h[n] 保存到同一张图中，便于对比。
    """
    plt.figure(figsize=(8, 5))

    plt.subplot(2, 1, 1)
    markerline, stemlines, baseline = plt.stem(n_x, x)
    plt.setp(markerline, markersize=6)
    plt.setp(stemlines, linewidth=1.5)
    plt.title("Input Signal x[n]")
    plt.xlabel("n")
    plt.ylabel("x[n]")
    plt.grid(True, linestyle="--", alpha=0.5)

    plt.subplot(2, 1, 2)
    markerline, stemlines, baseline = plt.stem(n_h, h)
    plt.setp(markerline, markersize=6)
    plt.setp(stemlines, linewidth=1.5)
    plt.title("Impulse Response h[n]")
    plt.xlabel("n")
    plt.ylabel("h[n]")
    plt.grid(True, linestyle="--", alpha=0.5)

    plt.tight_layout()
    plt.savefig(save_path, dpi=300)
    plt.close()


# 当前脚本目录：task1_convolution/scripts
script_dir = os.path.dirname(os.path.abspath(__file__))

# 项目目录：task1_convolution
project_dir = os.path.dirname(script_dir)

# Step 01 输出目录
results_dir = os.path.join(project_dir, "results", "step01_signals")
os.makedirs(results_dir, exist_ok=True)

print("========== Task1 Step 01：定义并绘制原始离散信号 ==========")
print("当前脚本目录：", script_dir)
print("项目目录：", project_dir)
print("输出目录：", results_dir)

# 定义输入信号 x[n]
x = np.array([1, 2, 3, 2, 1])
n_x = np.arange(len(x))

# 定义系统冲激响应 h[n]
h = np.array([1, 1, 1])
n_h = np.arange(len(h))

print("输入信号 x[n] =", x)
print("x[n] 的时间序号 n =", n_x)
print("系统冲激响应 h[n] =", h)
print("h[n] 的时间序号 n =", n_h)

# 保存 x[n] 图像
x_signal_path = os.path.join(results_dir, "01_x_signal.png")
save_stem_plot(
    n_x,
    x,
    title="Input Signal x[n]",
    xlabel="n",
    ylabel="x[n]",
    save_path=x_signal_path
)

# 保存 h[n] 图像
h_signal_path = os.path.join(results_dir, "02_h_signal.png")
save_stem_plot(
    n_h,
    h,
    title="Impulse Response h[n]",
    xlabel="n",
    ylabel="h[n]",
    save_path=h_signal_path
)

# 保存合并图像
combined_path = os.path.join(results_dir, "03_original_signals.png")
save_two_signal_plot(n_x, x, n_h, h, combined_path)

print("x[n] 图像已保存：", x_signal_path)
print("h[n] 图像已保存：", h_signal_path)
print("原始信号合并图已保存：", combined_path)
print("Step 01 完成。")