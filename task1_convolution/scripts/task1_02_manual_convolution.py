import os
import numpy as np
import matplotlib.pyplot as plt

# ==============================
# Task1 卷积实验
# Step 02：手写卷积计算过程
# 输入：
# 1. x[n] = [1, 2, 3, 2, 1]
# 2. h[n] = [1, 1, 1]
#
# 输出：
# results/step02_manual_convolution/
# 01_manual_convolution_result.png
# 02_manual_convolution_process.txt
# ==============================


def manual_convolution(x, h):
    """
    手写离散卷积计算。
    y[n] = sum x[k] * h[n-k]
    """
    len_x = len(x)
    len_h = len(h)
    len_y = len_x + len_h - 1

    y = np.zeros(len_y, dtype=float)
    process_lines = []

    process_lines.append("Task1 Step 02：手写离散卷积计算过程")
    process_lines.append("=" * 50)
    process_lines.append(f"x[n] = {x.tolist()}")
    process_lines.append(f"h[n] = {h.tolist()}")
    process_lines.append("")
    process_lines.append("卷积定义：")
    process_lines.append("y[n] = Σ x[k] h[n-k]")
    process_lines.append("")
    process_lines.append(f"输出长度：len(y) = len(x) + len(h) - 1 = {len_x} + {len_h} - 1 = {len_y}")
    process_lines.append("")

    for n in range(len_y):
        current_terms = []
        current_sum = 0

        for k in range(len_x):
            h_index = n - k

            if 0 <= h_index < len_h:
                product = x[k] * h[h_index]
                current_sum += product
                current_terms.append(f"x[{k}]·h[{h_index}] = {x[k]}×{h[h_index]} = {product}")

        y[n] = current_sum

        process_lines.append(f"n = {n}")
        if current_terms:
            for term in current_terms:
                process_lines.append("  " + term)
        process_lines.append(f"  y[{n}] = {current_sum}")
        process_lines.append("")

    process_lines.append("=" * 50)
    process_lines.append(f"最终手写卷积结果 y[n] = {y.astype(int).tolist()}")

    return y, process_lines


def save_convolution_plot(n_y, y, save_path):
    """
    保存手写卷积结果图。
    """
    plt.figure(figsize=(8, 4))

    markerline, stemlines, baseline = plt.stem(n_y, y)
    plt.setp(markerline, markersize=6)
    plt.setp(stemlines, linewidth=1.5)
    plt.setp(baseline, linewidth=1)

    plt.title("Manual Convolution Result y[n] = x[n] * h[n]")
    plt.xlabel("n")
    plt.ylabel("y[n]")
    plt.grid(True, linestyle="--", alpha=0.5)
    plt.tight_layout()
    plt.savefig(save_path, dpi=300)
    plt.close()


# 当前脚本目录：task1_convolution/scripts
script_dir = os.path.dirname(os.path.abspath(__file__))

# 项目目录：task1_convolution
project_dir = os.path.dirname(script_dir)

# Step 02 输出目录
results_dir = os.path.join(project_dir, "results", "step02_manual_convolution")
os.makedirs(results_dir, exist_ok=True)

print("========== Task1 Step 02：手写卷积计算过程 ==========")
print("当前脚本目录：", script_dir)
print("项目目录：", project_dir)
print("输出目录：", results_dir)

# 定义信号
x = np.array([1, 2, 3, 2, 1])
h = np.array([1, 1, 1])

# 手写卷积计算
y_manual, process_lines = manual_convolution(x, h)

# 输出时间序号
n_y = np.arange(len(y_manual))

print("输入信号 x[n] =", x)
print("系统冲激响应 h[n] =", h)
print("手写卷积结果 y[n] =", y_manual.astype(int))
print("y[n] 的时间序号 n =", n_y)

# 保存卷积结果图
result_plot_path = os.path.join(results_dir, "01_manual_convolution_result.png")
save_convolution_plot(n_y, y_manual, result_plot_path)

# 保存计算过程 txt
process_txt_path = os.path.join(results_dir, "02_manual_convolution_process.txt")
with open(process_txt_path, "w", encoding="utf-8") as f:
    for line in process_lines:
        f.write(line + "\n")

print("手写卷积结果图已保存：", result_plot_path)
print("手写卷积计算过程已保存：", process_txt_path)
print("Step 02 完成。")