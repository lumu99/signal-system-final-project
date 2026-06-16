import os
import cv2
import numpy as np

# ==============================
# Task3 图片信号处理系统
# Step 01：读取原始图片并转换为灰度图
# 输出：
# 1. 01_original_image.png
# 2. 02_gray_image.png
# ==============================


def cv_imread_chinese_path(file_path):
    """
    读取包含中文路径的图片。
    OpenCV 的 cv2.imread 在 Windows 中文路径下可能失败，
    因此使用 np.fromfile + cv2.imdecode。
    """
    image_data = np.fromfile(file_path, dtype=np.uint8)
    image = cv2.imdecode(image_data, cv2.IMREAD_COLOR)
    return image


def cv_imwrite_chinese_path(file_path, image):
    """
    保存到包含中文路径的位置。
    OpenCV 的 cv2.imwrite 在 Windows 中文路径下也可能不稳定，
    因此使用 cv2.imencode + tofile。
    """
    ext = os.path.splitext(file_path)[1]
    success, encoded_image = cv2.imencode(ext, image)

    if success:
        encoded_image.tofile(file_path)
        return True
    return False


# 当前脚本目录：task3_image_signal/scripts
script_dir = os.path.dirname(os.path.abspath(__file__))

# 项目目录：task3_image_signal
project_dir = os.path.dirname(script_dir)

# 输入图片路径
input_path = os.path.join(project_dir, "input", "input_image.jpg")

# 第 1 步输出目录
results_dir = os.path.join(project_dir, "results", "step01_read_gray")
os.makedirs(results_dir, exist_ok=True)

print("========== Task3 Step 01：读取图片并灰度化 ==========")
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
    print("原始图片已保存：", original_path)
    print("灰度图片已保存：", gray_path)
    print("Step 01 完成。")