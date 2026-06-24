<a id="top"></a>

<p align="center">
  <img src="docs/images/banner.png" width="100%" alt="Signals and Systems Visual Lab Banner">
</p>

<h1 align="center">🎧📊 信号与系统可视化实验项目</h1>

<p align="center">
  <b>一个将“采样、卷积、傅里叶变换、频域滤波”可视化、可交互、可复现的 Python 实验项目</b>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.12-blue?style=flat-square&logo=python" alt="Python">
  <img src="https://img.shields.io/badge/NumPy-Scientific%20Computing-013243?style=flat-square&logo=numpy" alt="NumPy">
  <img src="https://img.shields.io/badge/Matplotlib-Visualization-blue?style=flat-square" alt="Matplotlib">
  <img src="https://img.shields.io/badge/SciPy-Audio%20Signal%20Processing-8CAAE6?style=flat-square&logo=scipy" alt="SciPy">
  <img src="https://img.shields.io/badge/OpenCV-Image%20Processing-5C3EE8?style=flat-square&logo=opencv" alt="OpenCV">
  <img src="https://img.shields.io/badge/Pillow-GIF%20Demo-green?style=flat-square" alt="Pillow">
  <img src="https://img.shields.io/badge/Status-Completed-brightgreen?style=flat-square" alt="Status">
</p>

<p align="center">
  <a href="#quick-start">🚀 Quick Start</a> ·
  <a href="#what-can-it-do">✨ What Can It Do</a> ·
  <a href="#project-gallery">🖼️ Gallery</a> ·
  <a href="#project-structure">📁 Structure</a> ·
  <a href="#summary">📝 Summary</a>
</p>

---

<a id="what-is-this"></a>

## 🌟 这是什么项目？

这是一个面向 **信号与系统学习与实验复现** 的 Python 可视化项目。
它不是单纯给出公式推导，而是把信号处理中的核心概念做成可以运行、可以观察、可以交互的实验流程。

你可以用它来：

* 🖱️ **手绘两条信号曲线**，观察采样后如何进行卷积；
* 🎧 **处理真实音频**，观察加噪、降噪和不同滤波器对波形与频谱的影响；
* 🖼️ **处理真实图像**，观察二维傅里叶变换、低通滤波和高通滤波的效果；
* 📊 将实验结果自动保存为图片、音频、CSV 数据和 GIF 动态演示；
* 📚 作为信号与系统课程实验、Python 信号处理入门、README 展示项目的参考。

> 💡 **小提示**
> 每个 Task 都有独立的详细说明文档，包含更完整的步骤解释、参数说明和结果分析：
> 👉 [Task1 README](task1_convolution/README.md)
> 👉 [Task2 README](task2_audio_signal/README.md)
> 👉 [Task3 README](task3_image_signal/README.md)

---

<a id="what-can-it-do"></a>

## ✨ 项目能做什么？

| 模块               | 你可以做什么                   | 适合学习的概念                 | 入口                             |
| ---------------- | ------------------------ | ----------------------- | ------------------------------ |
| 🖱️ Task1 手绘信号卷积 | 用鼠标画两条曲线，程序自动采样并计算卷积     | 采样、离散信号、卷积、关键点坐标        | [进入 Task1](task1_convolution)  |
| 🎧 Task2 音频信号处理  | 对真实音频加噪、降噪，并进行低通/带通/高通滤波 | 时域波形、频谱、FFT、滤波器、反变换     | [进入 Task2](task2_audio_signal) |
| 🖼️ Task3 图像频域滤波 | 对真实图像做傅里叶频谱分析，并进行低通/高通滤波 | 二维傅里叶变换、低频/高频、图像平滑、边缘增强 | [进入 Task3](task3_image_signal) |

---

<a id="project-gallery"></a>

## 🖼️ 项目效果预览

### 🖱️ Task1：手绘信号与卷积结果

| 手绘信号 1                                                                                                                                                             | 手绘信号 2                                                                                                                                                             |
| ------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| <a href="task1_convolution/results/01_signal1_handdraw.png"><img src="task1_convolution/results/01_signal1_handdraw.png" width="100%" alt="Signal 1 Handdraw"></a> | <a href="task1_convolution/results/02_signal2_handdraw.png"><img src="task1_convolution/results/02_signal2_handdraw.png" width="100%" alt="Signal 2 Handdraw"></a> |

| 采样信号对比                                                                                                                                                         | 卷积输出                                                                                                                                                                    |
| -------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| <a href="task1_convolution/results/05_sampled_signals.png"><img src="task1_convolution/results/05_sampled_signals.png" width="100%" alt="Sampled Signals"></a> | <a href="task1_convolution/results/06_convolution_result.png"><img src="task1_convolution/results/06_convolution_result.png" width="100%" alt="Convolution Result"></a> |

Task1 的核心思想是：
先把手绘曲线变成离散采样点，再对两组采样序列进行卷积计算，从而直观看到“两个信号滑动重叠累加”后的输出结果。

👉 查看完整过程说明：[Task1 详细 README](task1_convolution/README.md)

---

### 🎧 Task2：音频处理动态演示

下面的 GIF 展示了音频在 **原始音频 → 加噪 → 降噪 → 低通 → 带通 → 高通** 过程中的波形和频谱变化。

<p align="center">
  <a href="task2_audio_signal/results/task2_audio_demo.gif">
    <img src="task2_audio_signal/results/task2_audio_demo.gif" width="85%" alt="Task2 Audio Processing Demo">
  </a>
</p>

> 💡 **小提示**
> GIF 只能展示波形和频谱变化，不能播放声音。
> 实际听感建议打开各步骤生成的 `.wav` 文件进行对比。

👉 查看完整处理流程：[Task2 详细 README](task2_audio_signal/README.md)

---

### 🖼️ Task3：图像傅里叶频域滤波

| 原始图像                                                                                                                                                                                      | 灰度图                                                                                                                                                                           | 傅里叶频谱                                                                                                                                                                                           |
| ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| <a href="task3_image_signal/results/final_results/01_original_image.png"><img src="task3_image_signal/results/final_results/01_original_image.png" width="100%" alt="Original Image"></a> | <a href="task3_image_signal/results/final_results/02_gray_image.png"><img src="task3_image_signal/results/final_results/02_gray_image.png" width="100%" alt="Gray Image"></a> | <a href="task3_image_signal/results/final_results/03_fourier_spectrum.png"><img src="task3_image_signal/results/final_results/03_fourier_spectrum.png" width="100%" alt="Fourier Spectrum"></a> |

| 低通滤波结果                                                                                                                                                                                    | 高通滤波结果                                                                                                                                                                                       |
| ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| <a href="task3_image_signal/results/final_results/06_lowpass_result.png"><img src="task3_image_signal/results/final_results/06_lowpass_result.png" width="100%" alt="Lowpass Result"></a> | <a href="task3_image_signal/results/final_results/09_highpass_result.png"><img src="task3_image_signal/results/final_results/09_highpass_result.png" width="100%" alt="Highpass Result"></a> |

低通滤波主要保留图像中的低频信息，使图像更加平滑；高通滤波主要保留高频信息，使边缘和轮廓更加明显。

👉 查看完整分析：[Task3 详细 README](task3_image_signal/README.md)

[返回顶部](#top)

---

<a id="workflow"></a>

## 🧭 整体流程

下面展示的是项目整体流程图：

<p align="center">
  <img src="docs/images/workflow.png" width="85%" alt="Project Workflow Diagram">
</p>

---

<a id="quick-start"></a>

## 🚀 快速开始

### 1. 克隆项目

```bash
git clone https://github.com/lumu99/signal-system-final-project.git
cd signal-system-final-project
```

### 2. 创建并激活虚拟环境

Windows PowerShell：

```powershell
python -m venv .venv
.venv\Scripts\activate
```

### 3. 安装依赖

```powershell
pip install -r requirements.txt
```

主要依赖包括：

```text
numpy
matplotlib
scipy
opencv-python
pillow
```

---

## ▶️ 如何运行？

### 🖱️ Task1：手绘信号卷积

Task1 是交互式实验，需要手动绘制两条曲线：

```powershell
python task1_convolution\scripts\task1_handdraw_sampling_convolution.py
```

操作方式：

| 操作      | 功能     |
| ------- | ------ |
| 鼠标左键拖动  | 绘制信号曲线 |
| `c`     | 清空当前曲线 |
| `Enter` | 确认当前曲线 |

程序会自动生成手绘图、采样图、卷积结果图、关键点坐标和采样数据。

---

### 🎧 Task2：音频信号处理

如果已经添加统一入口，可以直接运行：

```powershell
python task2_audio_signal\main.py
```

Task2 会输出处理后的 `.wav` 音频、波形图、频谱图、滤波器响应图和 Demo GIF。

---

### 🖼️ Task3：图像频域滤波

如果已经添加统一入口，可以直接运行：

```powershell
python task3_image_signal\main.py
```

Task3 会输出原图、灰度图、傅里叶频谱图、低通滤波结果和高通滤波结果。

[返回顶部](#top)

---

<a id="project-structure"></a>

## 📁 项目结构

```text
signal_final_project
│
├── docs/
│   └── images/
│       └── banner.png
│
├── task1_convolution/
│   ├── README.md
│   ├── scripts/
│   │   └── task1_handdraw_sampling_convolution.py
│   └── results/
│       ├── 01_signal1_handdraw.png
│       ├── 02_signal2_handdraw.png
│       ├── 03_signal1_sampling.png
│       ├── 04_signal2_sampling.png
│       ├── 05_sampled_signals.png
│       ├── 06_convolution_result.png
│       ├── 07_key_points.csv
│       ├── 08_sampled_data.csv
│       └── 09_process_note.txt
│
├── task2_audio_signal/
│   ├── README.md
│   ├── main.py
│   ├── input/
│   │   └── input_audio.wav
│   ├── scripts/
│   │   ├── task2_01_read_audio.py
│   │   ├── task2_02_add_noise.py
│   │   ├── task2_03_denoise.py
│   │   ├── task2_04_lowpass.py
│   │   ├── task2_05_bandpass.py
│   │   ├── task2_06_highpass.py
│   │   └── task2_07_make_demo_gif.py
│   └── results/
│       ├── task2_audio_demo.gif
│       ├── demo_frames/
│       ├── step01_read_audio/
│       ├── step02_add_noise/
│       ├── step03_denoise/
│       ├── step04_lowpass/
│       ├── step05_bandpass/
│       └── step06_highpass/
│
├── task3_image_signal/
│   ├── README.md
│   ├── main.py
│   ├── input/
│   │   └── input_image.jpg
│   ├── scripts/
│   │   ├── task3_01_read_gray.py
│   │   ├── task3_02_fourier_spectrum.py
│   │   ├── task3_03_lowpass.py
│   │   ├── task3_04_highpass.py
│   │   └── task3_final_image_filter.py
│   └── results/
│       ├── step01_read_gray/
│       ├── step02_fourier_spectrum/
│       ├── step03_lowpass/
│       ├── step04_highpass/
│       └── final_results/
│
├── README.md
├── requirements.txt
└── .gitignore
```

> 已为 Task2 和 Task3 添加统一入口文件，可直接运行 `main.py` 执行完整流程。

[返回顶部](#top)

---

<a id="modules"></a>

## 🧩 模块说明

### 🖱️ Task1：手绘信号卷积

Task1 更适合用来理解“卷积到底在做什么”。

| 内容   | 说明                          |
| ---- | --------------------------- |
| 输入方式 | 鼠标手绘两条信号曲线                  |
| 坐标范围 | `x ∈ [-5, 5]`，`y ∈ [-3, 3]` |
| 采样点数 | 50                          |
| 输出范围 | 卷积后横坐标范围为 `[-10, 10]`       |
| 数据输出 | 关键点坐标、采样数据、卷积数据             |

关键数据文件：

* [`07_key_points.csv`](task1_convolution/results/07_key_points.csv)
* [`08_sampled_data.csv`](task1_convolution/results/08_sampled_data.csv)
* [`09_process_note.txt`](task1_convolution/results/09_process_note.txt)

---

### 🎧 Task2：音频信号处理

Task2 更适合用来观察“音频在频域中如何被改变”。

| 阶段   | 作用         | 可查看文件                                                               |
| ---- | ---------- | ------------------------------------------------------------------- |
| 原始音频 | 观察原始波形和频谱  | [`step01_read_audio`](task2_audio_signal/results/step01_read_audio) |
| 加噪声  | 模拟背景白噪声    | [`step02_add_noise`](task2_audio_signal/results/step02_add_noise)   |
| 降噪   | 抑制部分随机噪声成分 | [`step03_denoise`](task2_audio_signal/results/step03_denoise)       |
| 低通滤波 | 保留低频，削弱高频  | [`step04_lowpass`](task2_audio_signal/results/step04_lowpass)       |
| 带通滤波 | 保留语音主体频段   | [`step05_bandpass`](task2_audio_signal/results/step05_bandpass)     |
| 高通滤波 | 保留高频，削弱低频  | [`step06_highpass`](task2_audio_signal/results/step06_highpass)     |

真实参数摘要：

| 项目       | 参数                                                   |
| -------- | ---------------------------------------------------- |
| 输入音频采样率  | 48000 Hz                                             |
| 音频时长     | 5.06 秒                                               |
| 加噪声      | `noise_level = 0.03`                                 |
| 降噪       | `threshold_ratio = 0.02`，`suppression_factor = 0.15` |
| 降噪前后 SNR | 13.70 dB → 15.71 dB                                  |
| 低通滤波     | 0 Hz ~ 1000 Hz                                       |
| 带通滤波     | 300 Hz ~ 3400 Hz                                     |
| 高通滤波     | 1000 Hz ~ 24000 Hz                                   |

---

### 🖼️ Task3：图像频域滤波

Task3 更适合用来理解“图像频率成分”与“图像视觉效果”的关系。

| 阶段     | 作用        | 可查看文件                                                                                                                                                                       |
| ------ | --------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 原图与灰度图 | 读取并统一处理图像 | [`01_original_image.png`](task3_image_signal/results/final_results/01_original_image.png)、[`02_gray_image.png`](task3_image_signal/results/final_results/02_gray_image.png) |
| 傅里叶频谱  | 查看图像频率分布  | [`03_fourier_spectrum.png`](task3_image_signal/results/final_results/03_fourier_spectrum.png)                                                                               |
| 低通滤波   | 平滑图像，削弱细节 | [`06_lowpass_result.png`](task3_image_signal/results/final_results/06_lowpass_result.png)                                                                                   |
| 高通滤波   | 突出边缘和轮廓   | [`09_highpass_result.png`](task3_image_signal/results/final_results/09_highpass_result.png)                                                                                 |

真实参数摘要：

| 项目     | 参数                                                            |
| ------ | ------------------------------------------------------------- |
| 输入图像   | [`input_image.jpg`](task3_image_signal/input/input_image.jpg) |
| 原始图像形状 | `(1279, 1706, 3)`                                             |
| 处理尺寸   | 512 × 512                                                     |
| 滤波半径   | `D0 = 50`                                                     |
| 低通效果   | 图像变平滑，细节减少                                                    |
| 高通效果   | 边缘增强，轮廓突出                                                     |

[返回顶部](#top)

---

<a id="use-cases"></a>

## 🧠 这个项目适合谁？

这个项目适合：

* 正在学习 **信号与系统** 的学生；
* 想用 Python 理解 **卷积、采样、傅里叶变换** 的初学者；
* 需要一个简单可复现的 **音频滤波实验模板** 的读者；
* 需要一个入门级 **图像频域滤波示例** 的读者；
* 想学习如何组织课程实验项目和 GitHub README 的同学。

你可以基于本项目继续扩展：

| 扩展方向  | 可以怎么做                       |
| ----- | --------------------------- |
| 卷积可视化 | 增加滑动翻转动画，展示卷积形成过程           |
| 音频处理  | 增加带阻滤波、自适应降噪、实时音频输入         |
| 图像处理  | 增加不同半径滤波对比、边缘检测、彩色图像频域处理    |
| 工程化   | 增加统一 `main.py`、参数配置文件、自动化测试 |
| 展示增强  | 给 Task3 也生成图像处理流程 GIF       |

[返回顶部](#top)

---

<a id="notes"></a>

## ⚠️ 注意事项

* Task1 是交互式程序，运行时需要手动绘制两条曲线
* Task2 的 GIF 只能展示波形和频谱变化，不能播放声音
* Task2 的真实听感应通过播放 `.wav` 文件比较
* Task3 的低通和高通滤波结果与输入图像内容有关
* 重新运行脚本会覆盖同名输出文件

---

<a id="summary"></a>

## 📝 项目总结

本项目把信号与系统中的关键知识点转化为三个可运行实验：

* Task1 让卷积从公式变成可见的手绘曲线和输出曲线；
* Task2 让音频滤波从抽象频域操作变成可听、可看、可比较的结果；
* Task3 让图像傅里叶变换和频域滤波变成直观的频谱图和重建图像。

整体来看，本项目可以作为一个面向学习者的信号处理可视化实验工具集。它适合用于课程实验复现、信号处理入门学习、Python 可视化练习，也可以作为后续扩展音频处理、图像处理和交互式信号演示项目的基础。

如果这个项目对你有帮助，可以基于它继续扩展更多信号与系统实验。

欢迎大家在项目中提出问题或分享想法，可以通过 [Issues](https://github.com/lumu99/signal-system-final-project/issues) 进行讨论；如果你觉得这个项目对你有帮助，也欢迎点一个 [⭐ Star](https://github.com/lumu99/signal-system-final-project) 支持一下！

<p align="center">
  <b>让信号不只停留在公式里，而是可以被看见、听见和操作。</b>
</p>

[返回顶部](#top)
