import os
import numpy as np
import matplotlib.pyplot as plt
from scipy.io import wavfile

# ==============================
# Task2 音频信号处理系统
# Step 04：低通滤波
#
# 输入：
# results/step01_read_audio/04_original_mono_audio.wav
#
# 输出：
# results/step04_lowpass/
# 01_lowpass_audio.wav
# 02_lowpass_waveform.png
# 03_lowpass_spectrum.png
# 04_lowpass_filter_response.png
# 05_lowpass_info.txt
# ==============================


def normalize_audio(audio):
    """
    将音频归一化到 [-1, 1]。
    """
    audio = audio.astype(np.float32)
    max_value = np.max(np.abs(audio))

    if max_value == 0:
        return audio

    return audio / max_value


def save_audio_wav(save_path, sample_rate, audio):
    """
    将 [-1, 1] 范围的浮点音频保存为 16-bit PCM wav。
    """
    audio_clipped = np.clip(audio, -1.0, 1.0)
    audio_int16 = (audio_clipped * 32767).astype(np.int16)
    wavfile.write(save_path, sample_rate, audio_int16)


def plot_waveform(audio, sample_rate, save_path, title):
    """
    绘制时域波形图。
    """
    duration = len(audio) / sample_rate
    time = np.linspace(0, duration, len(audio), endpoint=False)

    plt.figure(figsize=(10, 4))
    plt.plot(time, audio, linewidth=0.8)
    plt.title(title)
    plt.xlabel("Time (s)")
    plt.ylabel("Amplitude")
    plt.grid(True, linestyle="--", alpha=0.5)
    plt.tight_layout()
    plt.savefig(save_path, dpi=300)
    plt.close()


def plot_spectrum(audio, sample_rate, save_path, title):
    """
    绘制单边幅度频谱图。
    """
    n = len(audio)
    fft_result = np.fft.rfft(audio)
    freqs = np.fft.rfftfreq(n, d=1 / sample_rate)
    magnitude = np.abs(fft_result) / n

    plt.figure(figsize=(10, 4))
    plt.plot(freqs, magnitude, linewidth=0.8)
    plt.title(title)
    plt.xlabel("Frequency (Hz)")
    plt.ylabel("Magnitude")
    plt.grid(True, linestyle="--", alpha=0.5)
    plt.xlim(0, min(8000, sample_rate / 2))
    plt.tight_layout()
    plt.savefig(save_path, dpi=300)
    plt.close()


def plot_filter_response(freqs, filter_mask, save_path, cutoff):
    """
    绘制低通滤波器频率响应。
    """
    plt.figure(figsize=(10, 4))
    plt.plot(freqs, filter_mask, linewidth=1.0)
    plt.title("Ideal Low-pass Filter Response")
    plt.xlabel("Frequency (Hz)")
    plt.ylabel("Gain")
    plt.grid(True, linestyle="--", alpha=0.5)
    plt.xlim(0, min(8000, freqs[-1]))
    plt.ylim(-0.1, 1.1)
    plt.axvline(cutoff, linestyle="--", linewidth=1.0)
    plt.tight_layout()
    plt.savefig(save_path, dpi=300)
    plt.close()


# 当前脚本目录：task2_audio_signal/scripts
script_dir = os.path.dirname(os.path.abspath(__file__))

# 项目目录：task2_audio_signal
project_dir = os.path.dirname(script_dir)

# 输入音频：Step 01 生成的标准化单声道音频
input_audio_path = os.path.join(
    project_dir,
    "results",
    "step01_read_audio",
    "04_original_mono_audio.wav"
)

# 输出目录
results_dir = os.path.join(project_dir, "results", "step04_lowpass")
os.makedirs(results_dir, exist_ok=True)

print("========== Task2 Step 04：低通滤波 ==========")
print("当前脚本目录：", script_dir)
print("项目目录：", project_dir)
print("输入音频路径：", input_audio_path)
print("音频是否存在：", os.path.exists(input_audio_path))

if not os.path.exists(input_audio_path):
    print("输入音频不存在！请先运行 task2_01_read_audio.py。")
else:
    sample_rate, audio = wavfile.read(input_audio_path)

    print("音频读取成功！")
    print("采样率 sample_rate =", sample_rate)
    print("音频数组形状 =", audio.shape)
    print("音频数据类型 =", audio.dtype)

    audio_normalized = normalize_audio(audio)

    # ==============================
    # 频域低通滤波
    # ==============================

    n = len(audio_normalized)

    # 傅里叶变换：时域 → 频域
    fft_result = np.fft.rfft(audio_normalized)

    # 对应频率轴
    freqs = np.fft.rfftfreq(n, d=1 / sample_rate)

    # 低通滤波参数
    lowpass_cutoff = 1000

    # 构造理想低通滤波器：保留 cutoff 以下频率
    lowpass_mask = np.zeros_like(freqs)
    lowpass_mask[freqs <= lowpass_cutoff] = 1

    # 频域滤波
    lowpass_fft = fft_result * lowpass_mask

    # 反傅里叶变换：频域 → 时域
    lowpass_audio = np.fft.irfft(lowpass_fft, n=n)

    # 防止幅值溢出
    lowpass_audio = np.clip(lowpass_audio, -1.0, 1.0)

    duration = len(lowpass_audio) / sample_rate

    print("音频时长 duration =", round(duration, 2), "秒")
    print("滤波方式：频域理想低通滤波")
    print("低通截止频率 lowpass_cutoff =", lowpass_cutoff, "Hz")
    print("保留频率范围：0 Hz ~", lowpass_cutoff, "Hz")
    print("低通滤波后最大幅值 =", np.max(np.abs(lowpass_audio)))

    # 保存低通滤波后的音频
    lowpass_audio_path = os.path.join(results_dir, "01_lowpass_audio.wav")
    save_audio_wav(lowpass_audio_path, sample_rate, lowpass_audio)

    # 保存低通滤波后的波形图
    lowpass_waveform_path = os.path.join(results_dir, "02_lowpass_waveform.png")
    plot_waveform(
        lowpass_audio,
        sample_rate,
        lowpass_waveform_path,
        "Low-pass Filtered Audio Waveform"
    )

    # 保存低通滤波后的频谱图
    lowpass_spectrum_path = os.path.join(results_dir, "03_lowpass_spectrum.png")
    plot_spectrum(
        lowpass_audio,
        sample_rate,
        lowpass_spectrum_path,
        "Low-pass Filtered Audio Magnitude Spectrum"
    )

    # 保存低通滤波器频率响应图
    lowpass_response_path = os.path.join(results_dir, "04_lowpass_filter_response.png")
    plot_filter_response(
        freqs,
        lowpass_mask,
        lowpass_response_path,
        lowpass_cutoff
    )

    # 保存参数说明
    lowpass_info_path = os.path.join(results_dir, "05_lowpass_info.txt")
    with open(lowpass_info_path, "w", encoding="utf-8") as f:
        f.write("Task2 Step 04：低通滤波参数记录\n")
        f.write("=" * 50 + "\n")
        f.write(f"输入音频：{input_audio_path}\n")
        f.write(f"采样率 sample_rate：{sample_rate} Hz\n")
        f.write(f"音频时长：{duration:.2f} 秒\n")
        f.write("滤波方式：频域理想低通滤波\n")
        f.write(f"低通截止频率 lowpass_cutoff：{lowpass_cutoff} Hz\n")
        f.write(f"保留频率范围：0 Hz ~ {lowpass_cutoff} Hz\n")
        f.write("\n")
        f.write("效果说明：低通滤波保留低频成分，削弱高频成分。\n")
        f.write("音频反变换回时域后，高频细节和尖锐成分减少，声音通常会变得更闷、更平滑。\n")
        f.write("对于语音信号而言，低通滤波会削弱部分齿音和高频清晰度，但能减少高频噪声。\n")

    print("低通滤波音频已保存：", lowpass_audio_path)
    print("低通滤波波形图已保存：", lowpass_waveform_path)
    print("低通滤波频谱图已保存：", lowpass_spectrum_path)
    print("低通滤波器频率响应图已保存：", lowpass_response_path)
    print("低通滤波参数文件已保存：", lowpass_info_path)
    print("Step 04 完成。")