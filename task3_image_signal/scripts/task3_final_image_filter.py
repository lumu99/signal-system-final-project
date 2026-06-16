import os
import cv2
import numpy as np
import matplotlib.pyplot as plt

# ==============================
# Task3 图片信号处理系统
# Final：二维傅里叶变换 + 低通滤波 + 高通滤波
# 输入：
# input/input_image.jpg
#
# 输出：
# results/final_results/
# 01_original_image.png
# 02_gray_image.png
# 03_fourier_spectrum.png
# 04_lowpass_mask.png
# 05_lowpass_spectrum.png
# 06_lowpass_result.png
# 07_highpass_mask.png
# 08_highpass_spectrum.png
# 09_highpass_result.png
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


def normalize_to_uint8(image):
    """
    将图像归一化到 0~255，并转换为 uint8。
    """
    image_min = np.min(image)
    image_max = np.max(image)

    if image_max - image_min == 0:
        return np.zeros_like(image, dtype=np.uint8)

    normalized = (image - image_min) / (image_max - image_min) * 255
    return normalized.astype(np.uint8)


def save_matplotlib_image(image, save_path, title="", cmap="gray"):
    """
    使用 matplotlib 保存频谱图、掩膜图。
    """
    plt.figure(figsize=(6, 6))
    plt.imshow(image, cmap=cmap)
    if title:
        plt.title(title)
    plt.axis("off")
    plt.tight_layout()
    plt.savefig(save_path, dpi=300, bbox_inches="tight", pad_inches=0.1)
    plt.close()


def create_ideal_lowpass_mask(rows, cols, D0):
    """
    创建理想圆形低通滤波器。
    中心半径 D0 内保留为 1，其余为 0。
    """
    crow, ccol = rows // 2, cols // 2
    y, x = np.ogrid[:rows, :cols]
    distance = np.sqrt((y - crow) ** 2 + (x - ccol) ** 2)

    mask = np.zeros((rows, cols), dtype=np.float32)
    mask[distance <= D0] = 1
    return mask


def create_ideal_highpass_mask(rows, cols, D0):
    """
    创建理想圆形高通滤波器。
    中心半径 D0 内置为 0，其余高频区域为 1。
    """
    lowpass_mask = create_ideal_lowpass_mask(rows, cols, D0)
    highpass_mask = 1 - lowpass_mask
    return highpass_mask


# 当前脚本目录：task3_image_signal/scripts
script_dir = os.path.dirname(os.path.abspath(__file__))

# 项目目录：task3_image_signal
project_dir = os.path.dirname(script_dir)

# 输入图片路径
input_path = os.path.join(project_dir, "input", "input_image.jpg")

# Final 输出目录
results_dir = os.path.join(project_dir, "results", "final_results")
os.makedirs(results_dir, exist_ok=True)

print("========== Task3 Final：图片频域滤波完整实验 ==========")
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

    # 1. 保存原始图片
    original_path = os.path.join(results_dir, "01_original_image.png")
    cv_imwrite_chinese_path(original_path, image)

    # 2. 灰度化 + 尺寸统一
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    gray_resized = cv2.resize(gray, (512, 512))

    gray_path = os.path.join(results_dir, "02_gray_image.png")
    cv_imwrite_chinese_path(gray_path, gray_resized)

    print("灰度图尺寸：", gray_resized.shape)

    # 3. 二维傅里叶变换
    gray_float = gray_resized.astype(np.float32)

    f = np.fft.fft2(gray_float)
    f_shift = np.fft.fftshift(f)

    magnitude_spectrum = np.log(1 + np.abs(f_shift))

    spectrum_path = os.path.join(results_dir, "03_fourier_spectrum.png")
    save_matplotlib_image(
        magnitude_spectrum,
        spectrum_path,
        title="Fourier Magnitude Spectrum",
        cmap="gray"
    )

    # 图像尺寸
    rows, cols = gray_resized.shape

    # 截止半径
    D0 = 50

    # 4. 低通滤波
    lowpass_mask = create_ideal_lowpass_mask(rows, cols, D0)

    lowpass_mask_path = os.path.join(results_dir, "04_lowpass_mask.png")
    save_matplotlib_image(
        lowpass_mask,
        lowpass_mask_path,
        title="Ideal Low-pass Filter Mask",
        cmap="gray"
    )

    lowpass_f_shift = f_shift * lowpass_mask

    lowpass_spectrum = np.log(1 + np.abs(lowpass_f_shift))
    lowpass_spectrum_path = os.path.join(results_dir, "05_lowpass_spectrum.png")
    save_matplotlib_image(
        lowpass_spectrum,
        lowpass_spectrum_path,
        title="Low-pass Filtered Spectrum",
        cmap="gray"
    )

    lowpass_f_ishift = np.fft.ifftshift(lowpass_f_shift)
    lowpass_image_complex = np.fft.ifft2(lowpass_f_ishift)
    lowpass_image = np.abs(lowpass_image_complex)
    lowpass_image_uint8 = normalize_to_uint8(lowpass_image)

    lowpass_result_path = os.path.join(results_dir, "06_lowpass_result.png")
    cv_imwrite_chinese_path(lowpass_result_path, lowpass_image_uint8)

    # 5. 高通滤波
    highpass_mask = create_ideal_highpass_mask(rows, cols, D0)

    highpass_mask_path = os.path.join(results_dir, "07_highpass_mask.png")
    save_matplotlib_image(
        highpass_mask,
        highpass_mask_path,
        title="Ideal High-pass Filter Mask",
        cmap="gray"
    )

    highpass_f_shift = f_shift * highpass_mask

    highpass_spectrum = np.log(1 + np.abs(highpass_f_shift))
    highpass_spectrum_path = os.path.join(results_dir, "08_highpass_spectrum.png")
    save_matplotlib_image(
        highpass_spectrum,
        highpass_spectrum_path,
        title="High-pass Filtered Spectrum",
        cmap="gray"
    )

    highpass_f_ishift = np.fft.ifftshift(highpass_f_shift)
    highpass_image_complex = np.fft.ifft2(highpass_f_ishift)
    highpass_image = np.abs(highpass_image_complex)
    highpass_image_uint8 = normalize_to_uint8(highpass_image)

    highpass_result_path = os.path.join(results_dir, "09_highpass_result.png")
    cv_imwrite_chinese_path(highpass_result_path, highpass_image_uint8)

    print("原始图片已保存：", original_path)
    print("灰度图片已保存：", gray_path)
    print("傅里叶频谱图已保存：", spectrum_path)
    print("低通滤波器掩膜图已保存：", lowpass_mask_path)
    print("低通滤波后频谱图已保存：", lowpass_spectrum_path)
    print("低通滤波结果图已保存：", lowpass_result_path)
    print("高通滤波器掩膜图已保存：", highpass_mask_path)
    print("高通滤波后频谱图已保存：", highpass_spectrum_path)
    print("高通滤波结果图已保存：", highpass_result_path)
    print("低通/高通滤波截止半径 D0 =", D0)
    print("Task3 Final 完成。")