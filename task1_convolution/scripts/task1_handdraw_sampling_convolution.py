import os
import csv
import numpy as np
import matplotlib.pyplot as plt

# ==============================
# Task1 手绘信号采样与卷积实验
#
# 作业要求：
# 1. 在屏幕上手绘任意两条信号曲线
# 2. 指定曲线最高点、最低点纵坐标 y_high、y_low
# 3. 指定曲线最左侧、最右侧横坐标 x_left、x_right
# 4. 对两条手绘曲线进行采样
# 5. 用采样后的两条曲线计算卷积输出
# 6. 保存手绘过程、采样过程、最终卷积图像和关键点坐标
#
# 运行方式：
# python task1_convolution\scripts\task1_handdraw_sampling_convolution.py
# ==============================


# ==============================
# 一、实验参数设置
# ==============================

# 横坐标范围：曲线最左侧和最右侧横坐标
X_LEFT = -5.0
X_RIGHT = 5.0

# 纵坐标范围：曲线最低点和最高点纵坐标
Y_LOW = -3.0
Y_HIGH = 3.0

# 采样点数
SAMPLE_NUM = 50

# 随机性说明：本实验为手绘输入，不使用随机信号


# ==============================
# 二、路径设置
# ==============================

script_dir = os.path.dirname(os.path.abspath(__file__))
project_dir = os.path.dirname(script_dir)
results_dir = os.path.join(project_dir, "results")
os.makedirs(results_dir, exist_ok=True)


# ==============================
# 三、绘图与数据处理函数
# ==============================

def draw_signal(signal_name, save_path):
    """
    使用鼠标在屏幕上手绘一条曲线。

    操作说明：
    1. 按住鼠标左键拖动，绘制曲线；
    2. 按 c 清空重画；
    3. 按 Enter 完成当前曲线绘制。
    """
    points_x = []
    points_y = []
    drawing = {"active": False}
    finished = {"done": False}

    fig, ax = plt.subplots(figsize=(8, 5))

    ax.set_title(
        f"Hand Draw {signal_name}\n"
        "Hold left mouse button to draw, press C to clear, press Enter to finish"
    )
    ax.set_xlabel("x")
    ax.set_ylabel("y")
    ax.set_xlim(X_LEFT, X_RIGHT)
    ax.set_ylim(Y_LOW, Y_HIGH)
    ax.grid(True, linestyle="--", alpha=0.5)

    line, = ax.plot([], [], linewidth=2)
    ax.axhline(0, linewidth=1)
    ax.axvline(0, linewidth=1)

    def update_line():
        line.set_data(points_x, points_y)
        fig.canvas.draw_idle()

    def on_press(event):
        if event.button == 1 and event.inaxes == ax:
            drawing["active"] = True
            if event.xdata is not None and event.ydata is not None:
                points_x.append(event.xdata)
                points_y.append(event.ydata)
                update_line()

    def on_motion(event):
        if drawing["active"] and event.inaxes == ax:
            if event.xdata is not None and event.ydata is not None:
                points_x.append(event.xdata)
                points_y.append(event.ydata)
                update_line()

    def on_release(event):
        if event.button == 1:
            drawing["active"] = False

    def on_key(event):
        if event.key == "c":
            points_x.clear()
            points_y.clear()
            update_line()
            print(f"{signal_name} 已清空，请重新绘制。")
        elif event.key == "enter":
            if len(points_x) < 5:
                print("绘制点数太少，请继续绘制后再按 Enter。")
            else:
                finished["done"] = True
                fig.savefig(save_path, dpi=300, bbox_inches="tight")
                plt.close(fig)

    fig.canvas.mpl_connect("button_press_event", on_press)
    fig.canvas.mpl_connect("motion_notify_event", on_motion)
    fig.canvas.mpl_connect("button_release_event", on_release)
    fig.canvas.mpl_connect("key_press_event", on_key)

    print("=" * 60)
    print(f"请在弹出的窗口中手绘 {signal_name}")
    print("操作：按住鼠标左键拖动绘制；按 c 清空；按 Enter 完成。")
    print("=" * 60)

    plt.show()

    if not finished["done"]:
        print(f"{signal_name} 绘制窗口已关闭。")

    return np.array(points_x), np.array(points_y)


def sample_handdraw_curve(points_x, points_y):
    """
    对手绘曲线进行等间隔采样。

    处理逻辑：
    1. 按横坐标从小到大排序；
    2. 去除重复横坐标；
    3. 在 [X_LEFT, X_RIGHT] 范围内等间隔采样；
    4. 使用线性插值得到采样点纵坐标。
    """
    sort_index = np.argsort(points_x)
    sorted_x = points_x[sort_index]
    sorted_y = points_y[sort_index]

    unique_x, unique_index = np.unique(sorted_x, return_index=True)
    unique_y = sorted_y[unique_index]

    sample_x = np.linspace(X_LEFT, X_RIGHT, SAMPLE_NUM)
    sample_y = np.interp(sample_x, unique_x, unique_y)

    return sample_x, sample_y


def plot_sampling_result(sample_x, sample_y, save_path, title):
    """
    绘制单条信号的采样结果。
    """
    plt.figure(figsize=(9, 5))
    plt.plot(sample_x, sample_y, linewidth=1.5, label="Sampled curve")
    plt.stem(sample_x, sample_y, basefmt=" ", label="Sampling points")
    plt.title(title)
    plt.xlabel("x")
    plt.ylabel("Amplitude")
    plt.xlim(X_LEFT, X_RIGHT)
    plt.ylim(Y_LOW, Y_HIGH)
    plt.grid(True, linestyle="--", alpha=0.5)
    plt.legend()
    plt.tight_layout()
    plt.savefig(save_path, dpi=300)
    plt.close()


def plot_sampled_signals(sample_x, sample_y1, sample_y2, save_path):
    """
    绘制两条采样信号对比图。
    """
    plt.figure(figsize=(9, 5))
    plt.plot(sample_x, sample_y1, marker="o", markersize=3, linewidth=1.2, label="Signal 1 sampled")
    plt.plot(sample_x, sample_y2, marker="s", markersize=3, linewidth=1.2, label="Signal 2 sampled")
    plt.title("Two Sampled Signals")
    plt.xlabel("x")
    plt.ylabel("Amplitude")
    plt.xlim(X_LEFT, X_RIGHT)
    plt.ylim(Y_LOW, Y_HIGH)
    plt.grid(True, linestyle="--", alpha=0.5)
    plt.legend()
    plt.tight_layout()
    plt.savefig(save_path, dpi=300)
    plt.close()


def compute_convolution(sample_y1, sample_y2):
    """
    根据采样后的离散信号计算卷积。

    说明：
    两条曲线是在同一横坐标范围内等间隔采样得到的。
    dx 为采样间隔。
    使用 np.convolve 进行离散卷积，并乘以 dx，使其更接近连续卷积的数值近似。
    """
    dx = (X_RIGHT - X_LEFT) / (SAMPLE_NUM - 1)
    conv_y = np.convolve(sample_y1, sample_y2) * dx

    conv_x_left = X_LEFT + X_LEFT
    conv_x_right = X_RIGHT + X_RIGHT
    conv_x = np.linspace(conv_x_left, conv_x_right, len(conv_y))

    return conv_x, conv_y, dx


def plot_convolution_result(conv_x, conv_y, save_path):
    """
    绘制卷积输出曲线。
    """
    plt.figure(figsize=(9, 5))
    plt.plot(conv_x, conv_y, linewidth=1.8)
    plt.title("Convolution Result of Two Sampled Signals")
    plt.xlabel("x")
    plt.ylabel("Convolution amplitude")
    plt.grid(True, linestyle="--", alpha=0.5)
    plt.tight_layout()
    plt.savefig(save_path, dpi=300)
    plt.close()


def get_key_points(x_data, y_data, signal_name):
    """
    获取一条曲线的上下左右关键点坐标。
    """
    max_index = int(np.argmax(y_data))
    min_index = int(np.argmin(y_data))

    key_points = [
        [signal_name, "left_point", float(x_data[0]), float(y_data[0])],
        [signal_name, "right_point", float(x_data[-1]), float(y_data[-1])],
        [signal_name, "highest_point", float(x_data[max_index]), float(y_data[max_index])],
        [signal_name, "lowest_point", float(x_data[min_index]), float(y_data[min_index])]
    ]

    return key_points


def save_key_points_csv(save_path, key_points):
    """
    保存上下左右关键点坐标。
    """
    with open(save_path, "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.writer(f)
        writer.writerow(["signal_name", "point_type", "x_coordinate", "y_coordinate"])
        writer.writerows(key_points)


def save_sampled_data_csv(save_path, sample_x, sample_y1, sample_y2, conv_x, conv_y):
    """
    保存采样数据和卷积结果数据。
    """
    max_len = max(len(sample_x), len(conv_x))

    with open(save_path, "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.writer(f)
        writer.writerow([
            "index",
            "sample_x",
            "signal1_sample_y",
            "signal2_sample_y",
            "conv_x",
            "conv_y"
        ])

        for i in range(max_len):
            row = [
                i,
                sample_x[i] if i < len(sample_x) else "",
                sample_y1[i] if i < len(sample_y1) else "",
                sample_y2[i] if i < len(sample_y2) else "",
                conv_x[i] if i < len(conv_x) else "",
                conv_y[i] if i < len(conv_y) else ""
            ]
            writer.writerow(row)


def save_process_note(save_path, dx, conv_x, conv_y):
    """
    保存实验过程说明，便于后续写报告。
    """
    with open(save_path, "w", encoding="utf-8") as f:
        f.write("Task1 手绘信号采样与卷积实验过程说明\n")
        f.write("=" * 60 + "\n\n")

        f.write("一、手绘过程\n")
        f.write("本实验通过鼠标在屏幕坐标系中手绘两条任意信号曲线。\n")
        f.write("绘制时，程序窗口中预先给定横坐标和纵坐标范围，用户按住鼠标左键拖动完成曲线绘制。\n")
        f.write("每条曲线绘制完成后按 Enter 键保存手绘图像。\n\n")

        f.write("二、曲线上下左右定位\n")
        f.write(f"曲线最左侧横坐标 x_left = {X_LEFT}\n")
        f.write(f"曲线最右侧横坐标 x_right = {X_RIGHT}\n")
        f.write(f"曲线最低点纵坐标 y_low = {Y_LOW}\n")
        f.write(f"曲线最高点纵坐标 y_high = {Y_HIGH}\n")
        f.write("上述参数用于建立屏幕绘图区域与实际信号坐标之间的对应关系。\n\n")

        f.write("三、采样过程\n")
        f.write(f"本实验在 [{X_LEFT}, {X_RIGHT}] 范围内对每条手绘曲线进行等间隔采样。\n")
        f.write(f"采样点数 sample_num = {SAMPLE_NUM}\n")
        f.write(f"采样间隔 dx = {dx}\n")
        f.write("程序先记录鼠标轨迹点，再按横坐标排序，并通过线性插值获得等间隔采样点。\n\n")

        f.write("四、卷积过程\n")
        f.write("采样后得到两组离散序列 x1[n] 和 x2[n]。\n")
        f.write("程序使用离散卷积计算输出序列，并乘以采样间隔 dx，使结果更接近连续卷积的数值近似。\n")
        f.write("卷积输出横坐标范围为两条输入信号横坐标范围的叠加。\n")
        f.write(f"卷积输出横坐标左端点 = {conv_x[0]}\n")
        f.write(f"卷积输出横坐标右端点 = {conv_x[-1]}\n")
        f.write(f"卷积输出点数 = {len(conv_y)}\n\n")

        f.write("五、实验效果\n")
        f.write("通过本实验可以观察到，两条手绘曲线经过采样后可以转化为离散信号，进而通过卷积计算得到输出曲线。\n")
        f.write("卷积结果反映了两条输入信号在平移和叠加过程中的相互作用。\n")


# ==============================
# 四、主程序
# ==============================

def main():
    print("========== Task1 手绘信号采样与卷积实验 ==========")
    print("实验参数：")
    print("x_left =", X_LEFT)
    print("x_right =", X_RIGHT)
    print("y_low =", Y_LOW)
    print("y_high =", Y_HIGH)
    print("sample_num =", SAMPLE_NUM)
    print()

    # 1. 手绘第一条信号
    signal1_handdraw_path = os.path.join(results_dir, "01_signal1_handdraw.png")
    signal1_x, signal1_y = draw_signal("Signal 1", signal1_handdraw_path)

    # 2. 手绘第二条信号
    signal2_handdraw_path = os.path.join(results_dir, "02_signal2_handdraw.png")
    signal2_x, signal2_y = draw_signal("Signal 2", signal2_handdraw_path)

    # 3. 判断绘制数据是否有效
    if len(signal1_x) < 5 or len(signal2_x) < 5:
        print("错误：手绘点数不足，无法进行采样和卷积。请重新运行程序并完整绘制两条曲线。")
        return

    # 4. 对两条手绘曲线采样
    sample_x, sample_y1 = sample_handdraw_curve(signal1_x, signal1_y)
    _, sample_y2 = sample_handdraw_curve(signal2_x, signal2_y)

    # 5. 保存采样过程图
    signal1_sampling_path = os.path.join(results_dir, "03_signal1_sampling.png")
    signal2_sampling_path = os.path.join(results_dir, "04_signal2_sampling.png")
    sampled_signals_path = os.path.join(results_dir, "05_sampled_signals.png")

    plot_sampling_result(
        sample_x,
        sample_y1,
        signal1_sampling_path,
        "Sampling Result of Signal 1"
    )

    plot_sampling_result(
        sample_x,
        sample_y2,
        signal2_sampling_path,
        "Sampling Result of Signal 2"
    )

    plot_sampled_signals(
        sample_x,
        sample_y1,
        sample_y2,
        sampled_signals_path
    )

    # 6. 卷积计算
    conv_x, conv_y, dx = compute_convolution(sample_y1, sample_y2)

    # 7. 保存卷积结果图
    convolution_result_path = os.path.join(results_dir, "06_convolution_result.png")
    plot_convolution_result(conv_x, conv_y, convolution_result_path)

    # 8. 保存关键点坐标
    key_points = []
    key_points.extend(get_key_points(sample_x, sample_y1, "signal1_sampled"))
    key_points.extend(get_key_points(sample_x, sample_y2, "signal2_sampled"))
    key_points.extend(get_key_points(conv_x, conv_y, "convolution_result"))

    key_points_path = os.path.join(results_dir, "07_key_points.csv")
    save_key_points_csv(key_points_path, key_points)

    # 9. 保存采样数据和卷积数据
    sampled_data_path = os.path.join(results_dir, "08_sampled_data.csv")
    save_sampled_data_csv(sampled_data_path, sample_x, sample_y1, sample_y2, conv_x, conv_y)

    # 10. 保存过程说明
    process_note_path = os.path.join(results_dir, "09_process_note.txt")
    save_process_note(process_note_path, dx, conv_x, conv_y)

    print("========== Task1 实验完成 ==========")
    print("手绘信号1图像已保存：", signal1_handdraw_path)
    print("手绘信号2图像已保存：", signal2_handdraw_path)
    print("信号1采样图已保存：", signal1_sampling_path)
    print("信号2采样图已保存：", signal2_sampling_path)
    print("两条采样信号对比图已保存：", sampled_signals_path)
    print("卷积结果图已保存：", convolution_result_path)
    print("关键点坐标表已保存：", key_points_path)
    print("采样数据表已保存：", sampled_data_path)
    print("实验过程说明已保存：", process_note_path)


if __name__ == "__main__":
    main()