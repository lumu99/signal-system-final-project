import os
import numpy as np
import matplotlib.pyplot as plt
from scipy.io import wavfile

# ==============================
# Task2 音频信号处理系统
# Step 02：添加白噪声
#
# 输入：
# results/step01_read_audio/04_original_mono_audio.wav
#
# 输出：
# results/step02_add_noise/
# 01_noisy_audio.wav
# 02_noisy_waveform.png
# 03_noisy_spectrum.png
# 04_noise_info.txt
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
    将 [-1, 1] 的浮点音频保存为 16-bit PCM wav。
    """
    audio_clipped = np.clip(audio, -1.0, 1.0)
    audio_int16 = (audio_clipped * 32767).astype(np.int16)
    wavfile.write(save_path, sample_rate, audio_int16)


def plot_waveform(audio, sample_rate, save_path):
    """
    绘制时域波形图。
    """
    duration = len(audio) / sample_rate
    time = np.linspace(0, duration, len(audio), endpoint=False)

    plt.figure(figsize=(10, 4))
    plt.plot(time, audio, linewidth=0.8)
    plt.title("Noisy Audio Waveform")
    plt.xlabel("Time (s)")
    plt.ylabel("Amplitude")
    plt.grid(True, linestyle="--", alpha=0.5)
    plt.tight_layout()
    plt.savefig(save_path, dpi=300)
    plt.close()


def plot_spectrum(audio, sample_rate, save_path):
    """
    绘制单边幅度频谱图。
    """
    n = len(audio)
    fft_result = np.fft.rfft(audio)
    freqs = np.fft.rfftfreq(n, d=1 / sample_rate)
    magnitude = np.abs(fft_result) / n

    plt.figure(figsize=(10, 4))
    plt.plot(freqs, magnitude, linewidth=0.8)
    plt.title("Noisy Audio Magnitude Spectrum")
    plt.xlabel("Frequency (Hz)")
    plt.ylabel("Magnitude")
    plt.grid(True, linestyle="--", alpha=0.5)
    plt.xlim(0, min(8000, sample_rate / 2))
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
results_dir = os.path.join(project_dir, "results", "step02_add_noise")
os.makedirs(results_dir, exist_ok=True)

print("========== Task2 Step 02：添加白噪声 ==========")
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

    # 归一化到 [-1, 1]
    audio_normalized = normalize_audio(audio)

    # 加噪参数
    noise_level = 0.03
    random_seed = 42

    np.random.seed(random_seed)
    noise = noise_level * np.random.randn(len(audio_normalized))

    noisy_audio = audio_normalized + noise

    # 防止超过 [-1, 1]
    noisy_audio = np.clip(noisy_audio, -1.0, 1.0)

    duration = len(noisy_audio) / sample_rate

    print("音频时长 duration =", round(duration, 2), "秒")
    print("噪声强度 noise_level =", noise_level)
    print("随机种子 random_seed =", random_seed)
    print("加噪后最大幅值 =", np.max(np.abs(noisy_audio)))

    # 保存带噪音频
    noisy_audio_path = os.path.join(results_dir, "01_noisy_audio.wav")
    save_audio_wav(noisy_audio_path, sample_rate, noisy_audio)

    # 保存带噪波形图
    noisy_waveform_path = os.path.join(results_dir, "02_noisy_waveform.png")
    plot_waveform(noisy_audio, sample_rate, noisy_waveform_path)

    # 保存带噪频谱图
    noisy_spectrum_path = os.path.join(results_dir, "03_noisy_spectrum.png")
    plot_spectrum(noisy_audio, sample_rate, noisy_spectrum_path)

    # 保存加噪信息
    noise_info_path = os.path.join(results_dir, "04_noise_info.txt")
    with open(noise_info_path, "w", encoding="utf-8") as f:
        f.write("Task2 Step 02：添加白噪声参数记录\n")
        f.write("=" * 50 + "\n")
        f.write(f"输入音频：{input_audio_path}\n")
        f.write(f"采样率 sample_rate：{sample_rate} Hz\n")
        f.write(f"音频时长：{duration:.2f} 秒\n")
        f.write(f"噪声类型：高斯白噪声\n")
        f.write(f"噪声强度 noise_level：{noise_level}\n")
        f.write(f"随机种子 random_seed：{random_seed}\n")
        f.write(f"加噪后最大幅值：{np.max(np.abs(noisy_audio))}\n")
        f.write("\n")
        f.write("效果说明：添加白噪声后，音频中会出现更明显的背景沙沙声；频谱图中表现为较宽频率范围内的随机成分增加。\n")

    print("带噪音频已保存：", noisy_audio_path)
    print("带噪音频波形图已保存：", noisy_waveform_path)
    print("带噪音频频谱图已保存：", noisy_spectrum_path)
    print("加噪参数文件已保存：", noise_info_path)
    print("Step 02 完成。")