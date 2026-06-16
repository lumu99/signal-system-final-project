import os
import numpy as np
import matplotlib.pyplot as plt
from scipy.io import wavfile

# ==============================
# Task2 音频信号处理系统
# Step 01：读取真实音频，显示时域波形和频谱图
#
# 输入：
# input/input_audio.wav
#
# 输出：
# results/step01_read_audio/
# 01_original_waveform.png
# 02_original_spectrum.png
# 03_audio_info.txt
# 04_original_mono_audio.wav
# ==============================


def normalize_audio(audio):
    """
    将音频归一化到 [-1, 1] 范围。
    """
    audio = audio.astype(np.float32)

    max_value = np.max(np.abs(audio))

    if max_value == 0:
        return audio

    return audio / max_value


def convert_to_mono(audio):
    """
    如果是双声道音频，则转换为单声道。
    如果本来就是单声道，则保持不变。
    """
    if audio.ndim == 2:
        audio = np.mean(audio, axis=1)

    return audio


def save_audio_wav(save_path, sample_rate, audio):
    """
    将 [-1, 1] 范围的浮点音频保存为 16-bit PCM wav。
    """
    audio_clipped = np.clip(audio, -1.0, 1.0)
    audio_int16 = (audio_clipped * 32767).astype(np.int16)
    wavfile.write(save_path, sample_rate, audio_int16)


def plot_waveform(audio, sample_rate, save_path):
    """
    绘制音频时域波形图。
    """
    duration = len(audio) / sample_rate
    time = np.linspace(0, duration, len(audio), endpoint=False)

    plt.figure(figsize=(10, 4))
    plt.plot(time, audio, linewidth=0.8)
    plt.title("Original Audio Waveform")
    plt.xlabel("Time (s)")
    plt.ylabel("Amplitude")
    plt.grid(True, linestyle="--", alpha=0.5)
    plt.tight_layout()
    plt.savefig(save_path, dpi=300)
    plt.close()


def plot_spectrum(audio, sample_rate, save_path):
    """
    绘制音频单边幅度频谱图。
    """
    n = len(audio)

    # 进行一维傅里叶变换
    fft_result = np.fft.rfft(audio)

    # 获取对应频率
    freqs = np.fft.rfftfreq(n, d=1 / sample_rate)

    # 计算幅度谱
    magnitude = np.abs(fft_result) / n

    plt.figure(figsize=(10, 4))
    plt.plot(freqs, magnitude, linewidth=0.8)
    plt.title("Original Audio Magnitude Spectrum")
    plt.xlabel("Frequency (Hz)")
    plt.ylabel("Magnitude")
    plt.grid(True, linestyle="--", alpha=0.5)

    # 语音主要观察 0~8000 Hz 即可，过宽会导致图不清楚
    plt.xlim(0, min(8000, sample_rate / 2))

    plt.tight_layout()
    plt.savefig(save_path, dpi=300)
    plt.close()


# 当前脚本目录：task2_audio_signal/scripts
script_dir = os.path.dirname(os.path.abspath(__file__))

# 项目目录：task2_audio_signal
project_dir = os.path.dirname(script_dir)

# 输入音频路径
input_audio_path = os.path.join(project_dir, "input", "input_audio.wav")

# 输出目录
results_dir = os.path.join(project_dir, "results", "step01_read_audio")
os.makedirs(results_dir, exist_ok=True)

print("========== Task2 Step 01：读取音频并绘制波形图和频谱图 ==========")
print("当前脚本目录：", script_dir)
print("项目目录：", project_dir)
print("输入音频路径：", input_audio_path)
print("音频是否存在：", os.path.exists(input_audio_path))

if not os.path.exists(input_audio_path):
    print("音频文件不存在！请将真实音频放入 input 文件夹，并命名为 input_audio.wav。")
else:
    # 读取 wav 音频
    sample_rate, audio = wavfile.read(input_audio_path)

    print("音频读取成功！")
    print("采样率 sample_rate =", sample_rate)
    print("原始音频数组形状 =", audio.shape)
    print("原始音频数据类型 =", audio.dtype)

    # 转单声道
    audio_mono = convert_to_mono(audio)

    # 归一化
    audio_normalized = normalize_audio(audio_mono)

    duration = len(audio_normalized) / sample_rate

    print("转单声道后音频长度 =", len(audio_normalized))
    print("音频时长 duration =", round(duration, 2), "秒")
    print("归一化后最大幅值 =", np.max(np.abs(audio_normalized)))

    # 保存标准化后的单声道音频
    mono_audio_path = os.path.join(results_dir, "04_original_mono_audio.wav")
    save_audio_wav(mono_audio_path, sample_rate, audio_normalized)

    # 保存时域波形图
    waveform_path = os.path.join(results_dir, "01_original_waveform.png")
    plot_waveform(audio_normalized, sample_rate, waveform_path)

    # 保存频谱图
    spectrum_path = os.path.join(results_dir, "02_original_spectrum.png")
    plot_spectrum(audio_normalized, sample_rate, spectrum_path)

    # 保存音频信息
    info_path = os.path.join(results_dir, "03_audio_info.txt")
    with open(info_path, "w", encoding="utf-8") as f:
        f.write("Task2 Step 01：音频基本信息\n")
        f.write("=" * 50 + "\n")
        f.write(f"输入音频路径：{input_audio_path}\n")
        f.write(f"采样率 sample_rate：{sample_rate} Hz\n")
        f.write(f"原始音频数组形状：{audio.shape}\n")
        f.write(f"原始音频数据类型：{audio.dtype}\n")
        f.write(f"单声道音频长度：{len(audio_normalized)} samples\n")
        f.write(f"音频时长：{duration:.2f} 秒\n")
        f.write(f"归一化后最大幅值：{np.max(np.abs(audio_normalized))}\n")

    print("原始音频波形图已保存：", waveform_path)
    print("原始音频频谱图已保存：", spectrum_path)
    print("音频信息文件已保存：", info_path)
    print("标准化单声道音频已保存：", mono_audio_path)
    print("Step 01 完成。")