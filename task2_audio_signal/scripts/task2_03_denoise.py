import os
import numpy as np
import matplotlib.pyplot as plt
from scipy.io import wavfile

# ==============================
# Task2 音频信号处理系统
# Step 03：频域阈值降噪
#
# 输入：
# results/step01_read_audio/04_original_mono_audio.wav
# results/step02_add_noise/01_noisy_audio.wav
#
# 输出：
# results/step03_denoise/
# 01_denoised_audio.wav
# 02_denoised_waveform.png
# 03_denoised_spectrum.png
# 04_denoise_info.txt
# 05_noisy_vs_denoised_waveform.png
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


def plot_waveform_comparison(noisy_audio, denoised_audio, sample_rate, save_path):
    """
    绘制带噪音频与降噪音频的波形对比图。
    """
    duration = len(noisy_audio) / sample_rate
    time = np.linspace(0, duration, len(noisy_audio), endpoint=False)

    plt.figure(figsize=(10, 6))

    plt.subplot(2, 1, 1)
    plt.plot(time, noisy_audio, linewidth=0.8)
    plt.title("Noisy Audio Waveform")
    plt.xlabel("Time (s)")
    plt.ylabel("Amplitude")
    plt.grid(True, linestyle="--", alpha=0.5)

    plt.subplot(2, 1, 2)
    plt.plot(time, denoised_audio, linewidth=0.8)
    plt.title("Denoised Audio Waveform")
    plt.xlabel("Time (s)")
    plt.ylabel("Amplitude")
    plt.grid(True, linestyle="--", alpha=0.5)

    plt.tight_layout()
    plt.savefig(save_path, dpi=300)
    plt.close()


def calculate_snr(reference_audio, test_audio):
    """
    计算信噪比 SNR。
    reference_audio：参考原始音频
    test_audio：待评估音频
    """
    min_len = min(len(reference_audio), len(test_audio))
    reference_audio = reference_audio[:min_len]
    test_audio = test_audio[:min_len]

    noise = test_audio - reference_audio

    signal_power = np.mean(reference_audio ** 2)
    noise_power = np.mean(noise ** 2)

    if noise_power == 0:
        return float("inf")

    snr = 10 * np.log10(signal_power / noise_power)
    return snr


# 当前脚本目录：task2_audio_signal/scripts
script_dir = os.path.dirname(os.path.abspath(__file__))

# 项目目录：task2_audio_signal
project_dir = os.path.dirname(script_dir)

# 输入音频路径
original_audio_path = os.path.join(
    project_dir,
    "results",
    "step01_read_audio",
    "04_original_mono_audio.wav"
)

noisy_audio_path = os.path.join(
    project_dir,
    "results",
    "step02_add_noise",
    "01_noisy_audio.wav"
)

# 输出目录
results_dir = os.path.join(project_dir, "results", "step03_denoise")
os.makedirs(results_dir, exist_ok=True)

print("========== Task2 Step 03：频域阈值降噪 ==========")
print("当前脚本目录：", script_dir)
print("项目目录：", project_dir)
print("原始音频路径：", original_audio_path)
print("带噪音频路径：", noisy_audio_path)
print("原始音频是否存在：", os.path.exists(original_audio_path))
print("带噪音频是否存在：", os.path.exists(noisy_audio_path))

if not os.path.exists(original_audio_path):
    print("原始单声道音频不存在！请先运行 task2_01_read_audio.py。")
elif not os.path.exists(noisy_audio_path):
    print("带噪音频不存在！请先运行 task2_02_add_noise.py。")
else:
    # 读取原始音频和带噪音频
    sample_rate_original, original_audio = wavfile.read(original_audio_path)
    sample_rate_noisy, noisy_audio = wavfile.read(noisy_audio_path)

    if sample_rate_original != sample_rate_noisy:
        print("错误：原始音频和带噪音频采样率不一致！")
    else:
        sample_rate = sample_rate_noisy

        print("音频读取成功！")
        print("采样率 sample_rate =", sample_rate)
        print("原始音频数组形状 =", original_audio.shape)
        print("带噪音频数组形状 =", noisy_audio.shape)

        # 归一化
        original_audio = normalize_audio(original_audio)
        noisy_audio = normalize_audio(noisy_audio)

        # ==============================
        # 频域阈值降噪
        # ==============================

        # 傅里叶变换
        fft_result = np.fft.rfft(noisy_audio)

        # 幅度谱
        magnitude = np.abs(fft_result)

        # 降噪参数
        threshold_ratio = 0.02
        suppression_factor = 0.15

        # 计算阈值
        magnitude_threshold = threshold_ratio * np.max(magnitude)

        # 对低幅度频率成分进行衰减，而不是完全置零，避免声音过度失真
        denoised_fft = fft_result.copy()
        low_magnitude_index = magnitude < magnitude_threshold
        denoised_fft[low_magnitude_index] = denoised_fft[low_magnitude_index] * suppression_factor

        # 反傅里叶变换，回到时域
        denoised_audio = np.fft.irfft(denoised_fft, n=len(noisy_audio))

        # 防止幅值溢出
        denoised_audio = np.clip(denoised_audio, -1.0, 1.0)

        duration = len(denoised_audio) / sample_rate

        # 计算信噪比变化
        snr_before = calculate_snr(original_audio, noisy_audio)
        snr_after = calculate_snr(original_audio, denoised_audio)

        print("音频时长 duration =", round(duration, 2), "秒")
        print("降噪方式：频域阈值降噪")
        print("threshold_ratio =", threshold_ratio)
        print("suppression_factor =", suppression_factor)
        print("幅度阈值 magnitude_threshold =", magnitude_threshold)
        print("被衰减的频率点数量 =", np.sum(low_magnitude_index))
        print("降噪前 SNR =", round(snr_before, 2), "dB")
        print("降噪后 SNR =", round(snr_after, 2), "dB")

        # 保存降噪音频
        denoised_audio_path = os.path.join(results_dir, "01_denoised_audio.wav")
        save_audio_wav(denoised_audio_path, sample_rate, denoised_audio)

        # 保存降噪波形图
        denoised_waveform_path = os.path.join(results_dir, "02_denoised_waveform.png")
        plot_waveform(
            denoised_audio,
            sample_rate,
            denoised_waveform_path,
            "Denoised Audio Waveform"
        )

        # 保存降噪频谱图
        denoised_spectrum_path = os.path.join(results_dir, "03_denoised_spectrum.png")
        plot_spectrum(
            denoised_audio,
            sample_rate,
            denoised_spectrum_path,
            "Denoised Audio Magnitude Spectrum"
        )

        # 保存降噪参数和效果说明
        denoise_info_path = os.path.join(results_dir, "04_denoise_info.txt")
        with open(denoise_info_path, "w", encoding="utf-8") as f:
            f.write("Task2 Step 03：频域阈值降噪参数记录\n")
            f.write("=" * 50 + "\n")
            f.write(f"原始音频：{original_audio_path}\n")
            f.write(f"带噪音频：{noisy_audio_path}\n")
            f.write(f"采样率 sample_rate：{sample_rate} Hz\n")
            f.write(f"音频时长：{duration:.2f} 秒\n")
            f.write("降噪方式：频域阈值降噪\n")
            f.write(f"threshold_ratio：{threshold_ratio}\n")
            f.write(f"suppression_factor：{suppression_factor}\n")
            f.write(f"幅度阈值 magnitude_threshold：{magnitude_threshold}\n")
            f.write(f"被衰减的频率点数量：{np.sum(low_magnitude_index)}\n")
            f.write(f"降噪前 SNR：{snr_before:.2f} dB\n")
            f.write(f"降噪后 SNR：{snr_after:.2f} dB\n")
            f.write("\n")
            f.write("效果说明：频域阈值降噪会抑制幅度较小、分布较随机的频率成分，从而减弱白噪声带来的背景沙沙声。\n")
            f.write("由于该方法不是完全理想的噪声分离，降噪后可能会损失一部分细节，使音频听感略微变平滑或变闷。\n")

        # 保存带噪与降噪波形对比图
        comparison_path = os.path.join(results_dir, "05_noisy_vs_denoised_waveform.png")
        plot_waveform_comparison(noisy_audio, denoised_audio, sample_rate, comparison_path)

        print("降噪音频已保存：", denoised_audio_path)
        print("降噪音频波形图已保存：", denoised_waveform_path)
        print("降噪音频频谱图已保存：", denoised_spectrum_path)
        print("降噪参数文件已保存：", denoise_info_path)
        print("带噪/降噪波形对比图已保存：", comparison_path)
        print("Step 03 完成。")