import os
import cv2
import numpy as np
import matplotlib.pyplot as plt

# ==============================
# Task3 图片信号处理系统
# Step 04：频域高通滤波
# 输入：
# 1. input/input_image.jpg
# 输出：
# 1. 01_original_image.png
# 2. 02_gray_image.png
# 3. 03_fourier_spectrum.png
# 4. 04_highpass_mask.png
# 5. 05_highpass_spectrum.png
# 6. 06_highpass_result.png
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
    将图像归一化到 0~255，并转换为 uint8，便于保存和显示。
    """
    image_min = np.min(image)
    image_max = np.max(image)

    if image_max - image_min == 0:
        return np.zeros_like(image, dtype=np.uint8)

    normalized = (image - image_min) / (image_max - image_min) * 255
    return normalized.astype(np.uint8)


def save_matplotlib_image(image, save_path, title="", cmap="gray"):
    """
    使用 matplotlib 保存图像，适合保存频谱图和滤波器掩膜图。
    """
    plt.figure(figsize=(6, 6))
    plt.imshow(image, cmap=cmap)
    if title:
        plt.title(title)
    plt.axis("off")
    plt.tight_layout()
    plt.savefig(save_path, dpi=300, bbox_inches="tight", pad_inches=0.1)
    plt.close()


def create_ideal_highpass_mask(rows, cols, D0):
    """
    创建理想圆形高通滤波器。
    D0 是截止半径。
    频谱中心半径 D0 内的低频区域置为 0，其余高频区域保留为 1。
    """
    crow, ccol = rows // 2, cols // 2
    y, x = np.ogrid[:rows, :cols]
    distance = np.sqrt((y - crow) ** 2 + (x - ccol) ** 2)

    mask = np.ones((rows, cols), dtype=np.float32)
    mask[distance <= D0] = 0
    return mask


# 当前脚本目录：task3_image_signal/scripts
script_dir = os.path.dirname(os.path.abspath(__file__))

# 项目目录：task3_image_signal
project_dir = os.path.dirname(script_dir)

# 输入图片路径
input_path = os.path.join(project_dir, "input", "input_image.jpg")

# Step 04 输出目录
results_dir = os.path.join(project_dir, "results", "step04_highpass")
os.makedirs(results_dir, exist_ok=True)

print("========== Task3 Step 04：频域高通滤波 ==========")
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

    # 转换为灰度图，并统一缩放为 512×512
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    gray_resized = cv2.resize(gray, (512, 512))

    gray_path = os.path.join(results_dir, "02_gray_image.png")
    cv_imwrite_chinese_path(gray_path, gray_resized)

    print("灰度图尺寸：", gray_resized.shape)

    # ==============================
    # 二维傅里叶变换
    # ==============================

    gray_float = gray_resized.astype(np.float32)

    # FFT2：空间域 → 频域
    f = np.fft.fft2(gray_float)

    # fftshift：将低频移动到中心
    f_shift = np.fft.fftshift(f)

    # 原始频谱图
    magnitude_spectrum = np.log(1 + np.abs(f_shift))

    spectrum_path = os.path.join(results_dir, "03_fourier_spectrum.png")
    save_matplotlib_image(
        magnitude_spectrum,
        spectrum_path,
        title="Fourier Magnitude Spectrum",
        cmap="gray"
    )

    # ==============================
    # 构造高通滤波器
    # ==============================

    rows, cols = gray_resized.shape

    # 截止半径 D0
    # D0 越小，去除的低频越少，高通结果保留更多内容
    # D0 越大，去除的低频越多，高通结果主要剩边缘和细节
    D0 = 50

    highpass_mask = create_ideal_highpass_mask(rows, cols, D0)

    highpass_mask_path = os.path.join(results_dir, "04_highpass_mask.png")
    save_matplotlib_image(
        highpass_mask,
        highpass_mask_path,
        title="Ideal High-pass Filter Mask",
        cmap="gray"
    )

    # ==============================
    # 频域高通滤波
    # ==============================

    # 频谱与高通掩膜相乘，去除中心低频部分，保留外围高频部分
    highpass_f_shift = f_shift * highpass_mask

    # 保存高通滤波后的频谱
    highpass_spectrum = np.log(1 + np.abs(highpass_f_shift))
    highpass_spectrum_path = os.path.join(results_dir, "05_highpass_spectrum.png")
    save_matplotlib_image(
        highpass_spectrum,
        highpass_spectrum_path,
        title="High-pass Filtered Spectrum",
        cmap="gray"
    )

    # 反中心化
    highpass_f_ishift = np.fft.ifftshift(highpass_f_shift)

    # IFFT2：频域 → 空间域
    highpass_image_complex = np.fft.ifft2(highpass_f_ishift)

    # 取幅值，得到高通滤波图像
    highpass_image = np.abs(highpass_image_complex)

    # 高通图像通常较暗，因此需要归一化增强显示
    highpass_image_uint8 = normalize_to_uint8(highpass_image)

    # 保存高通结果
    highpass_result_path = os.path.join(results_dir, "06_highpass_result.png")
    cv_imwrite_chinese_path(highpass_result_path, highpass_image_uint8)

    print("原始图片已保存：", original_path)
    print("灰度图片已保存：", gray_path)
    print("傅里叶频谱图已保存：", spectrum_path)
    print("高通滤波器掩膜图已保存：", highpass_mask_path)
    print("高通滤波后频谱图已保存：", highpass_spectrum_path)
    print("高通滤波结果图已保存：", highpass_result_path)
    print("高通滤波截止半径 D0 =", D0)
    print("Step 04 完成。")