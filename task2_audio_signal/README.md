# Task2 音频信号处理系统实验说明

## 一、实验任务

本实验为《信号与系统》课程期末大作业中的 Task2：音频信号处理系统。

任务要求为：输入一段音频后，显示音频的时域信号图和频谱图，设计滤波器实现加噪声与降噪处理，并分别进行低通、带通、高通滤波，最后将处理后的频域信号反变换回时域音频信号，观察不同操作对音频的影响。

本实验以真实音频文件作为输入信号，利用傅里叶变换分析音频的频域特征，并在频域中实现噪声处理和滤波处理。实验最终生成多个阶段的 `.wav` 音频文件、时域波形图、频域频谱图、滤波器响应图和参数记录文件，并进一步生成动态 GIF 演示图，用于在 README 中展示音频处理流程。

---

## 二、实验环境

| 项目    | 内容                                    |
| ----- | ------------------------------------- |
| 操作系统  | Windows                               |
| 编程语言  | Python 3.12                           |
| 开发工具  | VS Code                               |
| 虚拟环境  | `.venv`                               |
| 主要依赖库 | `numpy`、`matplotlib`、`scipy`、`pillow` |

安装依赖命令：

```bash
pip install numpy matplotlib scipy pillow
```

如果使用项目根目录中的 `requirements.txt`，可以执行：

```bash
pip install -r requirements.txt
```

---

## 三、项目结构

```text
task2_audio_signal
│  README.md
│
├─input
│      input_audio.wav
│
├─results
│  │  task2_audio_demo.gif
│  │
│  ├─demo_frames
│  │      01_original_audio.png
│  │      02_noisy_audio.png
│  │      03_denoised_audio.png
│  │      04_lowpass_audio.png
│  │      05_bandpass_audio.png
│  │      06_highpass_audio.png
│  │
│  ├─step01_read_audio
│  │      01_original_waveform.png
│  │      02_original_spectrum.png
│  │      03_audio_info.txt
│  │      04_original_mono_audio.wav
│  │
│  ├─step02_add_noise
│  │      01_noisy_audio.wav
│  │      02_noisy_waveform.png
│  │      03_noisy_spectrum.png
│  │      04_noise_info.txt
│  │
│  ├─step03_denoise
│  │      01_denoised_audio.wav
│  │      02_denoised_waveform.png
│  │      03_denoised_spectrum.png
│  │      04_denoise_info.txt
│  │      05_noisy_vs_denoised_waveform.png
│  │
│  ├─step04_lowpass
│  │      01_lowpass_audio.wav
│  │      02_lowpass_waveform.png
│  │      03_lowpass_spectrum.png
│  │      04_lowpass_filter_response.png
│  │      05_lowpass_info.txt
│  │
│  ├─step05_bandpass
│  │      01_bandpass_audio.wav
│  │      02_bandpass_waveform.png
│  │      03_bandpass_spectrum.png
│  │      04_bandpass_filter_response.png
│  │      05_bandpass_info.txt
│  │
│  └─step06_highpass
│         01_highpass_audio.wav
│         02_highpass_waveform.png
│         03_highpass_spectrum.png
│         04_highpass_filter_response.png
│         05_highpass_info.txt
│
└─scripts
       task2_01_read_audio.py
       task2_02_add_noise.py
       task2_03_denoise.py
       task2_04_lowpass.py
       task2_05_bandpass.py
       task2_06_highpass.py
       task2_07_make_demo_gif.py
```

---

## 四、代码文件说明

| 文件名                         | 功能                           |
| --------------------------- | ---------------------------- |
| `task2_01_read_audio.py`    | 读取真实音频，转换为单声道，绘制原始波形图和频谱图    |
| `task2_02_add_noise.py`     | 对原始音频添加高斯白噪声，保存带噪音频、波形图和频谱图  |
| `task2_03_denoise.py`       | 使用频域阈值方法对带噪音频进行降噪            |
| `task2_04_lowpass.py`       | 设计频域理想低通滤波器并处理音频             |
| `task2_05_bandpass.py`      | 设计频域理想带通滤波器并处理音频             |
| `task2_06_highpass.py`      | 设计频域理想高通滤波器并处理音频             |
| `task2_07_make_demo_gif.py` | 读取各阶段音频结果，生成波形和频谱动态 Demo GIF |

---

## 五、输入音频信息

本实验输入音频文件为：

```text
input/input_audio.wav
```

音频基本参数如下：

| 项目      | 数值       |
| ------- | -------- |
| 采样率     | 48000 Hz |
| 原始声道    | 双声道      |
| 处理方式    | 转换为单声道   |
| 原始数据类型  | int16    |
| 音频样本点数  | 243072   |
| 音频时长    | 5.06 秒   |
| 归一化幅值范围 | [-1, 1]  |

实验中先将双声道音频转换为单声道，并进行归一化处理，便于后续频域分析、加噪声、降噪和滤波处理。

---

## 六、运行方式

在项目总目录 `signal_final_project` 下依次运行：

```powershell
python task2_audio_signal\scripts\task2_01_read_audio.py
python task2_audio_signal\scripts\task2_02_add_noise.py
python task2_audio_signal\scripts\task2_03_denoise.py
python task2_audio_signal\scripts\task2_04_lowpass.py
python task2_audio_signal\scripts\task2_05_bandpass.py
python task2_audio_signal\scripts\task2_06_highpass.py
python task2_audio_signal\scripts\task2_07_make_demo_gif.py
```

如果在 Linux 或 macOS 环境下运行，可以使用：

```bash
python task2_audio_signal/scripts/task2_01_read_audio.py
python task2_audio_signal/scripts/task2_02_add_noise.py
python task2_audio_signal/scripts/task2_03_denoise.py
python task2_audio_signal/scripts/task2_04_lowpass.py
python task2_audio_signal/scripts/task2_05_bandpass.py
python task2_audio_signal/scripts/task2_06_highpass.py
python task2_audio_signal/scripts/task2_07_make_demo_gif.py
```

---

## 七、Demo 动态演示

下图展示了 Task2 音频信号处理流程中时域波形和频域频谱的动态变化过程。

![Task2 Audio Processing Demo](results/task2_audio_demo.gif)

该 GIF 依次展示了六个阶段：

1. Original Audio：原始单声道音频；
2. Noisy Audio：添加高斯白噪声后的音频；
3. Denoised Audio：频域阈值降噪后的音频；
4. Low-pass Filtered Audio：低通滤波后的音频；
5. Band-pass Filtered Audio：带通滤波后的音频；
6. High-pass Filtered Audio：高通滤波后的音频。

每一帧上半部分为时域波形图，下半部分为频域幅度谱图。该动态图用于直观展示不同处理操作对音频信号时域特征和频域特征的影响。

需要说明的是，GIF 只能展示波形和频谱变化，不能播放声音。实际听感效果应通过播放各步骤生成的 `.wav` 文件进行比较。

---

## 八、实验原理

### 1. 音频信号的时域表示

音频信号本质上是一维离散时间信号。采样率表示每秒采集的样本点数量。本实验中音频采样率为 48000 Hz，即每秒包含 48000 个采样点。

时域波形图可以展示音频信号幅值随时间变化的情况。

### 2. 音频信号的频域表示

通过傅里叶变换，可以将音频信号从时域转换到频域，从而观察不同频率成分的分布情况。

本实验使用一维快速傅里叶变换：

```python
fft_result = np.fft.rfft(audio)
freqs = np.fft.rfftfreq(n, d=1 / sample_rate)
```

其中：

* `rfft()` 用于计算实值音频信号的单边频谱；
* `rfftfreq()` 用于生成对应的频率坐标；
* 幅度谱用于观察不同频率成分的强弱。

### 3. 频域滤波思想

频域滤波的核心思想是：先将音频从时域转换到频域，再根据频率范围构造滤波器掩膜，对不同频率成分进行保留或抑制，最后通过傅里叶反变换回到时域。

本实验中使用：

```python
filtered_fft = fft_result * filter_mask
filtered_audio = np.fft.irfft(filtered_fft, n=n)
```

### 4. 加噪声与降噪思想

加噪声部分采用高斯白噪声，将随机噪声叠加到原始音频信号中，用于模拟实际环境中可能出现的背景噪声。

降噪部分采用频域阈值降噪方法。其基本思想是：对带噪音频进行傅里叶变换后，根据频谱幅度大小判断部分低幅度随机频率成分，并对其进行衰减。之后通过傅里叶反变换将处理后的频域信号恢复到时域音频信号。

---

## 九、实验步骤与结果说明

### Step 01：读取真实音频并绘制波形图和频谱图

运行文件：

```powershell
python task2_audio_signal\scripts\task2_01_read_audio.py
```

主要操作：

1. 读取 `input/input_audio.wav`；
2. 将双声道音频转换为单声道；
3. 将音频幅值归一化到 `[-1, 1]`；
4. 绘制原始音频时域波形图；
5. 绘制原始音频频谱图；
6. 保存标准化后的单声道音频。

输出目录：

```text
results/step01_read_audio
```

输出文件：

| 文件名                          | 含义         |
| ---------------------------- | ---------- |
| `01_original_waveform.png`   | 原始音频时域波形图  |
| `02_original_spectrum.png`   | 原始音频频谱图    |
| `03_audio_info.txt`          | 音频基本参数记录   |
| `04_original_mono_audio.wav` | 标准化后的单声道音频 |

---

### Step 02：添加白噪声

运行文件：

```powershell
python task2_audio_signal\scripts\task2_02_add_noise.py
```

主要操作：

1. 读取 Step 01 中生成的单声道音频；
2. 生成高斯白噪声；
3. 将噪声叠加到原始音频信号中；
4. 保存带噪音频；
5. 绘制带噪音频的波形图和频谱图。

加噪参数如下：

| 参数            | 数值    | 说明             |
| ------------- | ----- | -------------- |
| 噪声类型          | 高斯白噪声 | 随机宽频噪声         |
| `noise_level` | 0.03  | 噪声强度           |
| `random_seed` | 42    | 固定随机种子，保证实验可复现 |

输出目录：

```text
results/step02_add_noise
```

输出文件：

| 文件名                     | 含义        |
| ----------------------- | --------- |
| `01_noisy_audio.wav`    | 添加白噪声后的音频 |
| `02_noisy_waveform.png` | 带噪音频时域波形图 |
| `03_noisy_spectrum.png` | 带噪音频频谱图   |
| `04_noise_info.txt`     | 加噪声参数记录   |

实验效果：添加白噪声后，音频中会出现较明显的背景沙沙声；从频谱图上看，较宽频率范围内的随机频率成分增强。

---

### Step 03：频域阈值降噪

运行文件：

```powershell
python task2_audio_signal\scripts\task2_03_denoise.py
```

主要操作：

1. 读取原始音频和带噪音频；
2. 对带噪音频进行傅里叶变换；
3. 计算频谱幅度；
4. 对幅度较小的频率成分进行衰减；
5. 通过傅里叶反变换恢复时域音频；
6. 保存降噪音频、波形图、频谱图和参数记录。

降噪参数如下：

| 参数                   | 数值       | 说明              |
| -------------------- | -------- | --------------- |
| 降噪方式                 | 频域阈值降噪   | 根据频谱幅度抑制噪声成分    |
| `threshold_ratio`    | 0.02     | 阈值比例            |
| `suppression_factor` | 0.15     | 低幅度频率成分衰减系数     |
| 幅度阈值                 | 57.11512 | 低于该幅度的频率成分被衰减   |
| 被衰减频率点数量             | 114227   | 被判定为低幅度成分的频率点数量 |

降噪前后信噪比如下：

| 指标      | 数值       |
| ------- | -------- |
| 降噪前 SNR | 13.70 dB |
| 降噪后 SNR | 15.71 dB |

输出目录：

```text
results/step03_denoise
```

输出文件：

| 文件名                                 | 含义         |
| ----------------------------------- | ---------- |
| `01_denoised_audio.wav`             | 降噪后的音频     |
| `02_denoised_waveform.png`          | 降噪后音频波形图   |
| `03_denoised_spectrum.png`          | 降噪后音频频谱图   |
| `04_denoise_info.txt`               | 降噪参数记录     |
| `05_noisy_vs_denoised_waveform.png` | 带噪与降噪波形对比图 |

实验效果：频域阈值降噪后，背景随机噪声有所减弱，信噪比由 13.70 dB 提升到 15.71 dB，说明降噪处理具有一定效果。但由于阈值降噪不能完全区分噪声和语音细节，降噪后音频可能略微变平滑或损失部分细节。

---

### Step 04：低通滤波

运行文件：

```powershell
python task2_audio_signal\scripts\task2_04_lowpass.py
```

主要操作：

1. 读取标准化单声道音频；
2. 对音频进行傅里叶变换；
3. 构造理想低通滤波器；
4. 保留低频成分，削弱高频成分；
5. 通过傅里叶反变换恢复时域音频；
6. 保存低通滤波后的音频、波形图、频谱图和滤波器响应图。

低通滤波参数如下：

| 参数      | 数值                 |
| ------- | ------------------ |
| 滤波方式    | 频域理想低通滤波           |
| 采样率     | 48000 Hz           |
| 截止频率    | 1000 Hz            |
| 保留频率范围  | 0 Hz ~ 1000 Hz     |
| 滤波后最大幅值 | 0.8591968828265509 |

输出目录：

```text
results/step04_lowpass
```

输出文件：

| 文件名                              | 含义         |
| -------------------------------- | ---------- |
| `01_lowpass_audio.wav`           | 低通滤波后的音频   |
| `02_lowpass_waveform.png`        | 低通滤波后波形图   |
| `03_lowpass_spectrum.png`        | 低通滤波后频谱图   |
| `04_lowpass_filter_response.png` | 低通滤波器频率响应图 |
| `05_lowpass_info.txt`            | 低通滤波参数记录   |

实验效果：低通滤波保留 1000 Hz 以下的低频成分，削弱高频细节。音频反变换回时域后，声音通常会变得更平滑、更低沉，但清晰度和尖锐细节下降。

---

### Step 05：带通滤波

运行文件：

```powershell
python task2_audio_signal\scripts\task2_05_bandpass.py
```

主要操作：

1. 读取标准化单声道音频；
2. 对音频进行傅里叶变换；
3. 构造理想带通滤波器；
4. 只保留指定频率范围内的成分；
5. 通过傅里叶反变换恢复时域音频；
6. 保存带通滤波后的音频、波形图、频谱图和滤波器响应图。

带通滤波参数如下：

| 参数      | 数值                 |
| ------- | ------------------ |
| 滤波方式    | 频域理想带通滤波           |
| 采样率     | 48000 Hz           |
| 带通下限频率  | 300 Hz             |
| 带通上限频率  | 3400 Hz            |
| 保留频率范围  | 300 Hz ~ 3400 Hz   |
| 滤波后最大幅值 | 0.9835171771270368 |

输出目录：

```text
results/step05_bandpass
```

输出文件：

| 文件名                               | 含义         |
| --------------------------------- | ---------- |
| `01_bandpass_audio.wav`           | 带通滤波后的音频   |
| `02_bandpass_waveform.png`        | 带通滤波后波形图   |
| `03_bandpass_spectrum.png`        | 带通滤波后频谱图   |
| `04_bandpass_filter_response.png` | 带通滤波器频率响应图 |
| `05_bandpass_info.txt`            | 带通滤波参数记录   |

实验效果：带通滤波只保留 300 Hz ~ 3400 Hz 之间的频率成分。该范围包含较多语音主体信息，因此处理后语音内容仍然可以辨认，但音色范围变窄，声音会更接近电话语音效果。

---

### Step 06：高通滤波

运行文件：

```powershell
python task2_audio_signal\scripts\task2_06_highpass.py
```

主要操作：

1. 读取标准化单声道音频；
2. 对音频进行傅里叶变换；
3. 构造理想高通滤波器；
4. 去除低频成分，保留高频成分；
5. 通过傅里叶反变换恢复时域音频；
6. 保存高通滤波后的音频、波形图、频谱图和滤波器响应图。

高通滤波参数如下：

| 参数      | 数值                 |
| ------- | ------------------ |
| 滤波方式    | 频域理想高通滤波           |
| 采样率     | 48000 Hz           |
| 截止频率    | 1000 Hz            |
| 保留频率范围  | 1000 Hz ~ 24000 Hz |
| 滤波后最大幅值 | 0.5837023866622842 |

输出目录：

```text
results/step06_highpass
```

输出文件：

| 文件名                               | 含义         |
| --------------------------------- | ---------- |
| `01_highpass_audio.wav`           | 高通滤波后的音频   |
| `02_highpass_waveform.png`        | 高通滤波后波形图   |
| `03_highpass_spectrum.png`        | 高通滤波后频谱图   |
| `04_highpass_filter_response.png` | 高通滤波器频率响应图 |
| `05_highpass_info.txt`            | 高通滤波参数记录   |

实验效果：高通滤波去除 1000 Hz 以下的低频成分，保留较高频率成分。音频反变换回时域后，低沉厚重的部分明显减弱，声音会变薄、变尖，高频细节和尖锐成分更加突出。

---

### Step 07：生成音频处理 Demo GIF

运行文件：

```powershell
python task2_audio_signal\scripts\task2_07_make_demo_gif.py
```

主要操作：

1. 读取原始音频、加噪音频、降噪音频、低通滤波音频、带通滤波音频和高通滤波音频；
2. 对每一个阶段重新绘制“时域波形 + 频域频谱”组合图；
3. 将六个阶段的图像帧保存到 `results/demo_frames`；
4. 将六张帧图像合成为 `task2_audio_demo.gif`；
5. 在 README 中以动态图形式展示完整音频信号处理流程。

输出目录：

```text
results/demo_frames
```

输出文件：

| 文件名                     | 含义             |
| ----------------------- | -------------- |
| `01_original_audio.png` | 原始音频波形与频谱组合图   |
| `02_noisy_audio.png`    | 加噪音频波形与频谱组合图   |
| `03_denoised_audio.png` | 降噪音频波形与频谱组合图   |
| `04_lowpass_audio.png`  | 低通滤波音频波形与频谱组合图 |
| `05_bandpass_audio.png` | 带通滤波音频波形与频谱组合图 |
| `06_highpass_audio.png` | 高通滤波音频波形与频谱组合图 |

最终 GIF 文件：

```text
results/task2_audio_demo.gif
```

说明：该 GIF 不是实验计算的必要步骤，而是对实验结果的动态展示。它可以更直观地表现不同音频处理阶段下时域波形和频域频谱的变化，但不能替代实际音频听感分析。实际听感仍需播放各步骤生成的 `.wav` 文件进行对比。

---

## 十、结果对比分析

不同处理方式对音频信号的影响如下：

| 操作   | 频域处理方式           | 听感变化       | 频谱变化        |
| ---- | ---------------- | ---------- | ----------- |
| 加噪声  | 添加高斯白噪声          | 出现背景沙沙声    | 宽频随机成分增加    |
| 降噪   | 抑制低幅度频率成分        | 噪声减弱，声音略平滑 | 随机小幅度频率成分减弱 |
| 低通滤波 | 保留 0~1000 Hz     | 声音变闷、变厚    | 高频成分明显减少    |
| 带通滤波 | 保留 300~3400 Hz   | 声音类似电话语音   | 低频和高频同时被削弱  |
| 高通滤波 | 保留 1000~24000 Hz | 声音变薄、变尖    | 低频成分明显减少    |

通过对比可以看出，频域滤波能够直接控制音频中不同频率成分的保留与削弱，从而改变音频的听感效果。低频部分通常影响声音的厚度和低沉感，高频部分影响声音的清晰度、尖锐感和细节表现。

从动态 Demo GIF 中也可以观察到，不同处理阶段的波形和频谱具有明显差异。加噪声后，频谱中宽频随机成分增强；降噪后，部分低幅度随机频率成分被抑制；低通滤波后，高频成分明显减少；带通滤波后，低频和高频同时被削弱；高通滤波后，低频成分明显减弱。

---

## 十一、实验结论

本实验完成了真实音频信号的读取、时域分析、频谱分析、加噪声、降噪、低通滤波、带通滤波、高通滤波和动态 Demo 展示。

实验结果表明，傅里叶变换可以有效展示音频信号的频率组成。通过在频域中构造不同类型的滤波器，可以有选择地保留或削弱不同频率范围的音频成分。低通滤波会削弱高频细节，使声音变得更平滑、更低沉；高通滤波会削弱低频成分，使声音变薄、变尖；带通滤波能够保留主要语音频段，使语音内容仍可辨认但音色范围变窄。频域阈值降噪能够减弱部分随机噪声，并使信噪比有所提升。

动态 Demo GIF 将六个音频处理阶段的时域波形和频域频谱进行连续展示，便于在 GitHub README 中快速查看实验流程和结果变化。需要注意的是，GIF 只展示波形和频谱变化，实际声音效果仍需要播放各步骤生成的音频文件进行判断。

本实验直观体现了信号与系统课程中傅里叶变换、频域分析和滤波器设计在音频信号处理中的应用。

---

## 十二、注意事项

1. 本实验输入音频应命名为 `input_audio.wav`，并放在 `input` 文件夹中；
2. 若输入音频为双声道，程序会自动转换为单声道；
3. 所有处理前都会将音频归一化到 `[-1, 1]` 范围；
4. 保存音频时统一转换为 16-bit PCM WAV 格式；
5. 本实验采用频域理想滤波器，滤波边界较直接，实验效果清晰；
6. 真实音频的频率成分较复杂，不同音频素材的滤波效果可能会有所差异；
7. 加噪声和降噪实验用于观察噪声对音频的影响，低通、带通、高通滤波实验用于观察不同频率成分对音频听感的影响；
8. `task2_audio_demo.gif` 只用于动态展示波形和频谱变化，不能播放声音；
9. 若重新运行前六个步骤并生成新的音频结果，应再次运行 `task2_07_make_demo_gif.py`，以更新 Demo GIF。
