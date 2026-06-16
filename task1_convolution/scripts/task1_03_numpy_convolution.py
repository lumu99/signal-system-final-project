import os
import numpy as np
import matplotlib.pyplot as plt

# ==============================
# Task1 卷积实验
# Step 03：使用 numpy.convolve 验证手写卷积结果
# 输入：
# 1. x[n] = [1, 2, 3, 2, 1]
# 2. h[n] = [1, 1, 1]
#
# 输出：
# results/step03_numpy_convolution/
# 01_numpy_convolution_result.png
# 02_manual_vs_numpy_comparison.png
# 03_verification_result.txt
# ==============================


def manual_convolution(x, h):
    """
    手写离散卷积计算。
    y[n] = Σ x[k] h[n-k]
    """
    len_x = len(x)
    len_h = len(h)
    len_y = len_x + len_h - 1

    y = np.zeros(len_y, dtype=float)

    for n in range(len_y):
        current_sum = 0

        for k in range(len_x):
            h_index = n - k

            if 0 <= h_index < len_h:
                current_sum += x[k] * h[h_index]

        y[n] = current_sum

    return y


def save_single_result_plot(n_y, y, save_path):
    """
    保存 numpy 卷积结果图。
    """
    plt.figure(figsize=(8, 4))

    markerline, stemlines, baseline = plt.stem(n_y, y)
    plt.setp(markerline, markersize=6)
    plt.setp(stemlines, linewidth=1.5)
    plt.setp(baseline, linewidth=1)

    plt.title("Numpy Convolution Result y[n] = x[n] * h[n]")
    plt.xlabel("n")
    plt.ylabel("y[n]")
    plt.grid(True, linestyle="--", alpha=0.5)
    plt.tight_layout()
    plt.savefig(save_path, dpi=300)
    plt.close()


def save_comparison_plot(n_y, y_manual, y_numpy, save_path):
    """
    保存手写卷积与 numpy 卷积结果对比图。
    """
    plt.figure(figsize=(8, 5))

    plt.stem(
        n_y,
        y_manual,
        linefmt="C0-",
        markerfmt="C0o",
        basefmt="k-",
        label="Manual convolution"
    )

    plt.stem(
        n_y,
        y_numpy,
        linefmt="C1--",
        markerfmt="C1x",
        basefmt="k-",
        label="Numpy convolve"
    )

    plt.title("Manual Convolution vs Numpy Convolution")
    plt.xlabel("n")
    plt.ylabel("y[n]")
    plt.grid(True, linestyle="--", alpha=0.5)
    plt.legend()
    plt.tight_layout()
    plt.savefig(save_path, dpi=300)
    plt.close()


# 当前脚本目录：task1_convolution/scripts
script_dir = os.path.dirname(os.path.abspath(__file__))

# 项目目录：task1_convolution
project_dir = os.path.dirname(script_dir)

# Step 03 输出目录
results_dir = os.path.join(project_dir, "results", "step03_numpy_convolution")
os.makedirs(results_dir, exist_ok=True)

print("========== Task1 Step 03：numpy.convolve 验证卷积结果 ==========")
print("当前脚本目录：", script_dir)
print("项目目录：", project_dir)
print("输出目录：", results_dir)

# 定义信号
x = np.array([1, 2, 3, 2, 1])
h = np.array([1, 1, 1])

# 手写卷积结果
y_manual = manual_convolution(x, h)

# numpy 卷积结果
y_numpy = np.convolve(x, h, mode="full")

# 输出时间序号
n_y = np.arange(len(y_numpy))

# 验证结果是否一致
is_equal = np.allclose(y_manual, y_numpy)

print("输入信号 x[n] =", x)
print("系统冲激响应 h[n] =", h)
print("手写卷积结果 y_manual[n] =", y_manual.astype(int))
print("numpy 卷积结果 y_numpy[n] =", y_numpy.astype(int))
print("两种结果是否一致：", is_equal)

# 保存 numpy 卷积结果图
numpy_plot_path = os.path.join(results_dir, "01_numpy_convolution_result.png")
save_single_result_plot(n_y, y_numpy, numpy_plot_path)

# 保存对比图
comparison_plot_path = os.path.join(results_dir, "02_manual_vs_numpy_comparison.png")
save_comparison_plot(n_y, y_manual, y_numpy, comparison_plot_path)

# 保存验证结果 txt
verification_txt_path = os.path.join(results_dir, "03_verification_result.txt")
with open(verification_txt_path, "w", encoding="utf-8") as f:
    f.write("Task1 Step 03：numpy.convolve 验证卷积结果\n")
    f.write("=" * 50 + "\n")
    f.write(f"x[n] = {x.tolist()}\n")
    f.write(f"h[n] = {h.tolist()}\n")
    f.write(f"手写卷积结果 y_manual[n] = {y_manual.astype(int).tolist()}\n")
    f.write(f"numpy 卷积结果 y_numpy[n] = {y_numpy.astype(int).tolist()}\n")
    f.write(f"两种结果是否一致：{is_equal}\n")
    f.write("\n")
    if is_equal:
        f.write("验证结论：手写卷积结果与 numpy.convolve 计算结果完全一致，说明手写卷积计算正确。\n")
    else:
        f.write("验证结论：两种卷积结果不一致，需要检查手写卷积计算过程。\n")

print("numpy 卷积结果图已保存：", numpy_plot_path)
print("手写卷积与 numpy 卷积对比图已保存：", comparison_plot_path)
print("验证结果已保存：", verification_txt_path)
print("Step 03 完成。")