import os
import numpy as np
import matplotlib.pyplot as plt
from scipy.io import wavfile

# ==============================
# Task2 音频信号处理系统
# Step 05：带通滤波
#
# 输入：
# results/step01_read_audio/04_original_mono_audio.wav
#
# 输出：
# results/step05_bandpass/
# 01_bandpass_audio.wav
# 02_bandpass_waveform.png
# 03_bandpass_spectrum.png
# 04_bandpass_filter_response.png
# 05_bandpass_info.txt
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


def plot_filter_response(freqs, filter_mask, save_path, bandpass_low, bandpass_high):
    """
    绘制带通滤波器频率响应。
    """
    plt.figure(figsize=(10, 4))
    plt.plot(freqs, filter_mask, linewidth=1.0)
    plt.title("Ideal Band-pass Filter Response")
    plt.xlabel("Frequency (Hz)")
    plt.ylabel("Gain")
    plt.grid(True, linestyle="--", alpha=0.5)
    plt.xlim(0, min(8000, freqs[-1]))
    plt.ylim(-0.1, 1.1)
    plt.axvline(bandpass_low, linestyle="--", linewidth=1.0)
    plt.axvline(bandpass_high, linestyle="--", linewidth=1.0)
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
results_dir = os.path.join(project_dir, "results", "step05_bandpass")
os.makedirs(results_dir, exist_ok=True)

print("========== Task2 Step 05：带通滤波 ==========")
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
    # 频域带通滤波
    # ==============================

    n = len(audio_normalized)

    # 傅里叶变换：时域 → 频域
    fft_result = np.fft.rfft(audio_normalized)

    # 对应频率轴
    freqs = np.fft.rfftfreq(n, d=1 / sample_rate)

    # 带通滤波参数
    bandpass_low = 300
    bandpass_high = 3400

    # 构造理想带通滤波器：只保留 bandpass_low ~ bandpass_high 之间的频率
    bandpass_mask = np.zeros_like(freqs)
    bandpass_mask[(freqs >= bandpass_low) & (freqs <= bandpass_high)] = 1

    # 频域滤波
    bandpass_fft = fft_result * bandpass_mask

    # 反傅里叶变换：频域 → 时域
    bandpass_audio = np.fft.irfft(bandpass_fft, n=n)

    # 防止幅值溢出
    bandpass_audio = np.clip(bandpass_audio, -1.0, 1.0)

    duration = len(bandpass_audio) / sample_rate

    print("音频时长 duration =", round(duration, 2), "秒")
    print("滤波方式：频域理想带通滤波")
    print("带通下限频率 bandpass_low =", bandpass_low, "Hz")
    print("带通上限频率 bandpass_high =", bandpass_high, "Hz")
    print("保留频率范围：", bandpass_low, "Hz ~", bandpass_high, "Hz")
    print("带通滤波后最大幅值 =", np.max(np.abs(bandpass_audio)))

    # 保存带通滤波后的音频
    bandpass_audio_path = os.path.join(results_dir, "01_bandpass_audio.wav")
    save_audio_wav(bandpass_audio_path, sample_rate, bandpass_audio)

    # 保存带通滤波后的波形图
    bandpass_waveform_path = os.path.join(results_dir, "02_bandpass_waveform.png")
    plot_waveform(
        bandpass_audio,
        sample_rate,
        bandpass_waveform_path,
        "Band-pass Filtered Audio Waveform"
    )

    # 保存带通滤波后的频谱图
    bandpass_spectrum_path = os.path.join(results_dir, "03_bandpass_spectrum.png")
    plot_spectrum(
        bandpass_audio,
        sample_rate,
        bandpass_spectrum_path,
        "Band-pass Filtered Audio Magnitude Spectrum"
    )

    # 保存带通滤波器频率响应图
    bandpass_response_path = os.path.join(results_dir, "04_bandpass_filter_response.png")
    plot_filter_response(
        freqs,
        bandpass_mask,
        bandpass_response_path,
        bandpass_low,
        bandpass_high
    )

    # 保存参数说明
    bandpass_info_path = os.path.join(results_dir, "05_bandpass_info.txt")
    with open(bandpass_info_path, "w", encoding="utf-8") as f:
        f.write("Task2 Step 05：带通滤波参数记录\n")
        f.write("=" * 50 + "\n")
        f.write(f"输入音频：{input_audio_path}\n")
        f.write(f"采样率 sample_rate：{sample_rate} Hz\n")
        f.write(f"音频时长：{duration:.2f} 秒\n")
        f.write("滤波方式：频域理想带通滤波\n")
        f.write(f"带通下限频率 bandpass_low：{bandpass_low} Hz\n")
        f.write(f"带通上限频率 bandpass_high：{bandpass_high} Hz\n")
        f.write(f"保留频率范围：{bandpass_low} Hz ~ {bandpass_high} Hz\n")
        f.write("\n")
        f.write("效果说明：带通滤波只保留指定频率范围内的成分，同时削弱低于下限频率和高于上限频率的成分。\n")
        f.write("对于语音信号而言，300 Hz ~ 3400 Hz 的频段包含较多语音主体信息，因此带通滤波后语音内容仍然可以辨认。\n")
        f.write("但是由于低频厚度和高频细节被削弱，声音会变得更像电话语音，音色范围变窄。\n")

    print("带通滤波音频已保存：", bandpass_audio_path)
    print("带通滤波波形图已保存：", bandpass_waveform_path)
    print("带通滤波频谱图已保存：", bandpass_spectrum_path)
    print("带通滤波器频率响应图已保存：", bandpass_response_path)
    print("带通滤波参数文件已保存：", bandpass_info_path)
    print("Step 05 完成。")