# Task3 图片信号处理系统实验说明

## 一、实验任务

本实验为《信号与系统》课程期末大作业中的 Task3：图片信号处理系统。

任务要求如下：

> 输入一张图片，实现频谱变换，进行低通滤波和高通滤波后反变换回原图，并分析低通滤波和高通滤波分别实现了什么效果。

本实验将图像看作二维离散信号，首先将输入图像转换为灰度图像，然后利用二维傅里叶变换将图像从空间域转换到频域。之后，在频域中分别构造理想低通滤波器和理想高通滤波器，对图像频谱进行滤波，最后通过二维傅里叶反变换得到滤波后的空间域图像。

---

## 二、实验环境

| 项目 | 内容 |
|---|---|
| 操作系统 | Windows |
| 编程语言 | Python 3.12 |
| 开发工具 | VS Code |
| 虚拟环境 | `.venv` |
| 主要依赖库 | `numpy`、`opencv-python`、`matplotlib` |

安装依赖命令：

```bash
pip install numpy opencv-python matplotlib
```

如果需要记录当前环境依赖，可以在项目根目录执行：

```bash
pip freeze > requirements.txt
```

---

## 三、项目结构

```text
task3_image_signal
│  README.md
│
├─input
│      input_image.jpg
│
├─results
│  ├─final_results
│  │      01_original_image.png
│  │      02_gray_image.png
│  │      03_fourier_spectrum.png
│  │      04_lowpass_mask.png
│  │      05_lowpass_spectrum.png
│  │      06_lowpass_result.png
│  │      07_highpass_mask.png
│  │      08_highpass_spectrum.png
│  │      09_highpass_result.png
│  │
│  ├─step01_read_gray
│  │      01_original_image.png
│  │      02_gray_image.png
│  │
│  ├─step02_fourier_spectrum
│  │      01_original_image.png
│  │      02_gray_image.png
│  │      03_fourier_spectrum.png
│  │
│  ├─step03_lowpass
│  │      01_original_image.png
│  │      02_gray_image.png
│  │      03_fourier_spectrum.png
│  │      04_lowpass_mask.png
│  │      05_lowpass_spectrum.png
│  │      06_lowpass_result.png
│  │
│  └─step04_highpass
│         01_original_image.png
│         02_gray_image.png
│         03_fourier_spectrum.png
│         04_highpass_mask.png
│         05_highpass_spectrum.png
│         06_highpass_result.png
│
└─scripts
       task3_01_read_gray.py
       task3_02_fourier_spectrum.py
       task3_03_lowpass.py
       task3_04_highpass.py
       task3_final_image_filter.py
```

---

## 四、目录说明

| 路径 | 说明 |
|---|---|
| `input/input_image.jpg` | 输入的原始图片 |
| `results/step01_read_gray` | 保存读取原图和灰度图的结果 |
| `results/step02_fourier_spectrum` | 保存傅里叶频谱分析结果 |
| `results/step03_lowpass` | 保存低通滤波实验结果 |
| `results/step04_highpass` | 保存高通滤波实验结果 |
| `results/final_results` | 保存最终完整实验结果 |
| `scripts` | 保存各步骤对应的 Python 代码 |
| `README.md` | 项目说明文档 |

---

## 五、代码文件说明

| 文件名 | 功能 |
|---|---|
| `task3_01_read_gray.py` | 读取输入图片，并转换为灰度图 |
| `task3_02_fourier_spectrum.py` | 对灰度图进行二维傅里叶变换，并保存频谱图 |
| `task3_03_lowpass.py` | 构造理想低通滤波器，完成低通滤波并反变换 |
| `task3_04_highpass.py` | 构造理想高通滤波器，完成高通滤波并反变换 |
| `task3_final_image_filter.py` | 完整实验程序，统一输出所有最终结果 |

---

## 六、运行方式

在 `task3_image_signal` 目录下运行以下命令。

### 1. 分步骤运行

```bash
python scripts/task3_01_read_gray.py
python scripts/task3_02_fourier_spectrum.py
python scripts/task3_03_lowpass.py
python scripts/task3_04_highpass.py
```

Windows PowerShell 中也可以使用：

```powershell
python scripts\task3_01_read_gray.py
python scripts\task3_02_fourier_spectrum.py
python scripts\task3_03_lowpass.py
python scripts\task3_04_highpass.py
```

### 2. 运行最终完整程序

```bash
python scripts/task3_final_image_filter.py
```

Windows PowerShell 中也可以使用：

```powershell
python scripts\task3_final_image_filter.py
```

---

## 七、主要实验参数

| 参数 | 设置值 | 说明 |
|---|---|---|
| 输入图片 | `input/input_image.jpg` | 原始输入图像 |
| 图像处理方式 | 灰度化处理 | 将彩色图像转换为单通道灰度图像 |
| 灰度图尺寸 | `512 × 512` | 为便于频域处理和结果展示，统一缩放 |
| 傅里叶变换 | `np.fft.fft2()` | 对二维图像信号进行傅里叶变换 |
| 频谱中心化 | `np.fft.fftshift()` | 将低频成分移动到频谱中心 |
| 反中心化 | `np.fft.ifftshift()` | 反变换前将频谱位置还原 |
| 反变换 | `np.fft.ifft2()` | 将频域信号转换回空间域 |
| 低通滤波器 | 理想圆形低通滤波器 | 保留中心低频成分 |
| 高通滤波器 | 理想圆形高通滤波器 | 去除中心低频成分，保留外围高频成分 |
| 截止半径 | `D0 = 50` | 控制低通和高通滤波范围 |

---

## 八、输出结果说明

最终完整程序 `task3_final_image_filter.py` 会将结果保存到：

```text
results/final_results
```

输出文件如下：

| 文件名 | 含义 |
|---|---|
| `01_original_image.png` | 原始输入图像 |
| `02_gray_image.png` | 灰度图像 |
| `03_fourier_spectrum.png` | 原始图像傅里叶幅度谱 |
| `04_lowpass_mask.png` | 低通滤波器掩膜 |
| `05_lowpass_spectrum.png` | 低通滤波后的频谱图 |
| `06_lowpass_result.png` | 低通滤波反变换后的图像 |
| `07_highpass_mask.png` | 高通滤波器掩膜 |
| `08_highpass_spectrum.png` | 高通滤波后的频谱图 |
| `09_highpass_result.png` | 高通滤波反变换后的图像 |

---

## 九、实验原理

### 1. 图像作为二维信号

灰度图像可以看作二维离散信号：

```text
f(x, y)
```

其中，`x` 和 `y` 表示像素位置，`f(x, y)` 表示该位置的灰度值。

因此，图像也可以像一维信号一样进行频域分析。

### 2. 二维傅里叶变换

二维傅里叶变换可以将图像从空间域转换到频域。空间域中观察到的是图像的亮度、边缘、纹理等视觉信息；频域中观察到的是不同频率成分的分布情况。

本实验使用：

```python
f = np.fft.fft2(gray_float)
f_shift = np.fft.fftshift(f)
```

其中：

- `fft2()` 用于进行二维傅里叶变换；
- `fftshift()` 用于将低频成分移动到频谱中心。

### 3. 幅度谱显示

傅里叶变换结果通常为复数，实验中主要显示其幅度谱：

```python
magnitude_spectrum = np.log(1 + np.abs(f_shift))
```

使用 `log(1 + abs(F))` 的原因是频谱幅度动态范围较大，直接显示可能导致细节不清晰。通过对数增强，可以更清楚地观察频谱结构。

### 4. 低频与高频含义

| 频率成分 | 图像含义 |
|---|---|
| 低频成分 | 图像整体亮度、大范围轮廓、平滑区域 |
| 高频成分 | 图像边缘、纹理、细节、灰度突变区域 |

---

## 十、低通滤波原理

低通滤波器保留频谱中心的低频成分，去除外围高频成分。

本实验采用理想圆形低通滤波器，定义如下：

```text
距离频谱中心小于等于 D0 的位置保留为 1
距离频谱中心大于 D0 的位置置为 0
```

其中，`D0` 为截止半径。

低通滤波后，图像中的高频细节被削弱，因此图像会变得更加平滑和模糊，但整体轮廓仍然可以保留。

---

## 十一、高通滤波原理

高通滤波器去除频谱中心的低频成分，保留外围高频成分。

本实验采用理想圆形高通滤波器，定义如下：

```text
距离频谱中心小于等于 D0 的位置置为 0
距离频谱中心大于 D0 的位置保留为 1
```

其中，`D0` 为截止半径。

高通滤波后，图像中的整体亮度和大范围平滑信息被削弱，边缘、轮廓和纹理细节更加明显。

---

## 十二、实验步骤

### Step 01：读取图片并灰度化

运行文件：

```bash
python scripts/task3_01_read_gray.py
```

主要操作：

1. 读取 `input/input_image.jpg`；
2. 将原始图像转换为灰度图；
3. 将灰度图缩放为 `512 × 512`；
4. 保存原始图像和灰度图。

输出目录：

```text
results/step01_read_gray
```

输出文件：

```text
01_original_image.png
02_gray_image.png
```

---

### Step 02：二维傅里叶变换与频谱显示

运行文件：

```bash
python scripts/task3_02_fourier_spectrum.py
```

主要操作：

1. 读取原始图片；
2. 转换为灰度图；
3. 使用 `fft2()` 进行二维傅里叶变换；
4. 使用 `fftshift()` 将低频成分移动到中心；
5. 使用对数幅度谱显示频谱。

输出目录：

```text
results/step02_fourier_spectrum
```

输出文件：

```text
01_original_image.png
02_gray_image.png
03_fourier_spectrum.png
```

---

### Step 03：低通滤波

运行文件：

```bash
python scripts/task3_03_lowpass.py
```

主要操作：

1. 对灰度图进行二维傅里叶变换；
2. 构造理想圆形低通滤波器；
3. 将频谱与低通掩膜相乘；
4. 对滤波后的频谱进行二维傅里叶反变换；
5. 保存低通滤波结果。

输出目录：

```text
results/step03_lowpass
```

输出文件：

```text
01_original_image.png
02_gray_image.png
03_fourier_spectrum.png
04_lowpass_mask.png
05_lowpass_spectrum.png
06_lowpass_result.png
```

---

### Step 04：高通滤波

运行文件：

```bash
python scripts/task3_04_highpass.py
```

主要操作：

1. 对灰度图进行二维傅里叶变换；
2. 构造理想圆形高通滤波器；
3. 将频谱与高通掩膜相乘；
4. 对滤波后的频谱进行二维傅里叶反变换；
5. 保存高通滤波结果。

输出目录：

```text
results/step04_highpass
```

输出文件：

```text
01_original_image.png
02_gray_image.png
03_fourier_spectrum.png
04_highpass_mask.png
05_highpass_spectrum.png
06_highpass_result.png
```

---

### Step 05：最终完整程序

运行文件：

```bash
python scripts/task3_final_image_filter.py
```

主要操作：

1. 读取原始图片；
2. 灰度化并统一尺寸；
3. 进行二维傅里叶变换；
4. 生成傅里叶幅度谱；
5. 构造低通滤波器并进行低通滤波；
6. 构造高通滤波器并进行高通滤波；
7. 保存完整实验结果。

输出目录：

```text
results/final_results
```

输出文件：

```text
01_original_image.png
02_gray_image.png
03_fourier_spectrum.png
04_lowpass_mask.png
05_lowpass_spectrum.png
06_lowpass_result.png
07_highpass_mask.png
08_highpass_spectrum.png
09_highpass_result.png
```

---

## 十三、实验结果分析

### 1. 傅里叶频谱分析

通过二维傅里叶变换得到的频谱图可以观察图像中不同频率成分的分布。经过 `fftshift()` 后，低频成分被移动到频谱中心，中心区域亮度较强，说明图像中包含较多低频成分，例如整体亮度和大范围轮廓信息。

### 2. 低通滤波结果分析

低通滤波保留频谱中心的低频成分，去除外围高频成分。实验结果中，低通滤波后的图像整体结构仍然存在，但边缘、纹理和细节明显减少，图像呈现模糊效果。

这说明图像中的低频成分主要对应整体轮廓、亮度变化和平滑区域，而高频成分主要对应细节和边缘。

### 3. 高通滤波结果分析

高通滤波去除频谱中心的低频成分，保留外围高频成分。实验结果中，高通滤波后的图像整体亮度明显减弱，但边缘、轮廓和局部纹理更加突出。

这说明图像中的高频成分主要对应灰度变化剧烈的区域，例如边缘、纹理和细节。高通滤波能够起到边缘增强和细节提取的作用。

### 4. 低通与高通滤波对比

| 滤波类型 | 保留内容 | 去除内容 | 图像效果 |
|---|---|---|---|
| 低通滤波 | 低频成分 | 高频成分 | 图像变平滑、变模糊 |
| 高通滤波 | 高频成分 | 低频成分 | 边缘和细节增强，整体亮度减弱 |

---

## 十四、实验结论

本实验完成了图像信号的频域分析和滤波处理。通过二维傅里叶变换，可以将图像从空间域转换到频域，观察图像的频率成分分布。通过低通滤波，可以保留图像的整体轮廓并削弱细节，使图像变得平滑和模糊；通过高通滤波，可以突出图像的边缘、纹理和细节。

实验结果表明，图像中的低频成分主要反映整体结构和亮度变化，高频成分主要反映边缘、纹理和细节变化。该实验直观体现了信号与系统课程中傅里叶变换和频域滤波的基本思想。

---

## 十五、注意事项

1. OpenCV 的 `cv2.imread()` 和 `cv2.imwrite()` 在 Windows 中文路径下可能出现读取或保存失败，因此本实验使用 `np.fromfile + cv2.imdecode` 读取图片，并使用 `cv2.imencode + tofile` 保存图片。
2. 频谱显示时需要使用 `log(1 + abs(F))` 进行对数增强，否则频谱图可能显示不清楚。
3. 进行傅里叶反变换前，需要使用 `ifftshift()` 将频谱从中心化状态还原。
4. 傅里叶反变换结果可能包含极小的复数误差，因此实验中使用 `np.abs()` 取幅值。
5. 高通滤波结果通常较暗，因此需要进行归一化处理，便于观察边缘和纹理。
6. 截止半径 `D0` 会影响滤波效果。`D0` 越小，低通滤波结果越模糊；`D0` 越大，高通滤波去除的低频成分越多。

---

## 十六、可扩展方向

在基础实验完成后，可以进一步扩展：

1. 设置不同截止半径 `D0`，比较不同滤波强度下的图像变化；
2. 使用 Butterworth 低通和高通滤波器，与理想滤波器进行对比；
3. 对图像加入噪声，再观察低通滤波的降噪效果；
4. 对彩色图像的 RGB 三个通道分别进行频域滤波；
5. 将滤波前后的频谱图和空间域图像进行并列展示，增强实验报告的可视化效果。