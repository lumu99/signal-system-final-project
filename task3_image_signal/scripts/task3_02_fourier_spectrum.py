import os
import cv2
import numpy as np
import matplotlib.pyplot as plt

# ==============================
# Task3 图片信号处理系统
# Step 02：二维傅里叶变换与频谱显示
# 输入：
# 1. input/input_image.jpg
# 输出：
# 1. 01_original_image.png
# 2. 02_gray_image.png
# 3. 03_fourier_spectrum.png
# ==============================


def cv_imread_chinese_path(file_path):
    """
    读取包含中文路径的图片。
    """
    image_data = np.fromfile(file_path, dtype=np.uint8)
    image = cv2.imdecode(image_data, cv2.IMREAD_COLOR)
    return image


def cv_imwrite_chinese_path(file_path, image):
    """
    保存到包含中文路径的位置。
    """
    ext = os.path.splitext(file_path)[1]
    success, encoded_image = cv2.imencode(ext, image)

    if success:
        encoded_image.tofile(file_path)
        return True
    return False


def save_matplotlib_image(image, save_path, title="", cmap="gray"):
    """
    使用 matplotlib 保存图像，适合保存频谱图。
    """
    plt.figure(figsize=(6, 6))
    plt.imshow(image, cmap=cmap)
    if title:
        plt.title(title)
    plt.axis("off")
    plt.tight_layout()
    plt.savefig(save_path, dpi=300, bbox_inches="tight", pad_inches=0.1)
    plt.close()


# 当前脚本目录：task3_image_signal/scripts
script_dir = os.path.dirname(os.path.abspath(__file__))

# 项目目录：task3_image_signal
project_dir = os.path.dirname(script_dir)

# 输入图片路径
input_path = os.path.join(project_dir, "input", "input_image.jpg")

# Step 02 输出目录
results_dir = os.path.join(project_dir, "results", "step02_fourier_spectrum")
os.makedirs(results_dir, exist_ok=True)

print("========== Task3 Step 02：二维傅里叶变换与频谱显示 ==========")
print("当前脚本目录：", script_dir)
print("项目目录：", project_dir)
print("输入图片路径：", input_path)
print("图片是否存在：", os.path.exists(input_path))

# 读取原始图片
image = cv_imread_chinese_path(input_path)

if image is None:
    print("图片读取失败！请检查 input_image.jpg 是否存在或图片是否损坏。")
else:
    print("图片读取成功！")
    print("原始图片尺寸：", image.shape)

    # 保存原始图片副本
    original_path = os.path.join(results_dir, "01_original_image.png")
    cv_imwrite_chinese_path(original_path, image)

    # 转换为灰度图
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # 为了后续频域处理和结果展示，统一缩放到 512×512
    gray_resized = cv2.resize(gray, (512, 512))

    # 保存灰度图
    gray_path = os.path.join(results_dir, "02_gray_image.png")
    cv_imwrite_chinese_path(gray_path, gray_resized)

    print("灰度图尺寸：", gray_resized.shape)

    # ==============================
    # 二维傅里叶变换
    # ==============================

    # 转换为浮点型，便于频域计算
    gray_float = gray_resized.astype(np.float32)

    # 二维傅里叶变换
    f = np.fft.fft2(gray_float)

    # 将低频成分移动到频谱中心
    f_shift = np.fft.fftshift(f)

    # 计算幅度谱
    # 使用 log(1 + abs(F)) 是为了增强显示效果，避免频谱动态范围过大导致图像看不清
    magnitude_spectrum = np.log(1 + np.abs(f_shift))

    # 保存频谱图
    spectrum_path = os.path.join(results_dir, "03_fourier_spectrum.png")
    save_matplotlib_image(
        magnitude_spectrum,
        spectrum_path,
        title="Fourier Magnitude Spectrum",
        cmap="gray"
    )

    print("原始图片已保存：", original_path)
    print("灰度图片已保存：", gray_path)
    print("傅里叶频谱图已保存：", spectrum_path)
    print("Step 02 完成。")