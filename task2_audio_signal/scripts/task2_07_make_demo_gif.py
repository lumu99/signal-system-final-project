import os
import numpy as np
import matplotlib.pyplot as plt
from scipy.io import wavfile
from PIL import Image

# ==============================
# Task2 音频信号处理系统
# Step 07：生成 README 动态 Demo GIF
#
# 功能：
# 1. 读取 Task2 各步骤生成的音频文件；
# 2. 为每个处理阶段绘制“时域波形 + 频域频谱”对比帧；
# 3. 将所有帧合成为 task2_audio_demo.gif；
# 4. 用于 GitHub README 中动态展示音频处理过程。
#
# 注意：
# GIF 只能展示波形和频谱变化，不能播放声音。
# 真正的听感效果仍需要打开各步骤输出的 wav 文件进行对比。
# ==============================


def normalize_audio(audio):
    """
    将音频归一化到 [-1, 1]。
    """
    audio = audio.astype(np.float32)

    if audio.ndim == 2:
        audio = np.mean(audio, axis=1)

    max_value = np.max(np.abs(audio))
    if max_value == 0:
        return audio

    return audio / max_value


def load_audio(audio_path):
    """
    读取 wav 音频并归一化。
    """
    sample_rate, audio = wavfile.read(audio_path)
    audio = normalize_audio(audio)
    return sample_rate, audio


def plot_waveform_and_spectrum(audio, sample_rate, title, description, save_path):
    """
    绘制单个处理阶段的时域波形图和频域频谱图。
    """
    duration = len(audio) / sample_rate
    time = np.linspace(0, duration, len(audio), endpoint=False)

    n = len(audio)
    fft_result = np.fft.rfft(audio)
    freqs = np.fft.rfftfreq(n, d=1 / sample_rate)
    magnitude = np.abs(fft_result) / n

    fig = plt.figure(figsize=(10, 7))

    fig.suptitle(title, fontsize=16, fontweight="bold")

    # 时域波形
    ax1 = plt.subplot(2, 1, 1)
    ax1.plot(time, audio, linewidth=0.8)
    ax1.set_title("Time-domain Waveform")
    ax1.set_xlabel("Time (s)")
    ax1.set_ylabel("Amplitude")
    ax1.set_xlim(0, duration)
    ax1.set_ylim(-1.05, 1.05)
    ax1.grid(True, linestyle="--", alpha=0.5)

    # 频域频谱
    ax2 = plt.subplot(2, 1, 2)
    ax2.plot(freqs, magnitude, linewidth=0.8)
    ax2.set_title("Frequency-domain Magnitude Spectrum")
    ax2.set_xlabel("Frequency (Hz)")
    ax2.set_ylabel("Magnitude")
    ax2.set_xlim(0, min(8000, sample_rate / 2))
    ax2.grid(True, linestyle="--", alpha=0.5)

    # 说明文字
    fig.text(
        0.5,
        0.01,
        description,
        ha="center",
        fontsize=10
    )

    plt.tight_layout(rect=[0, 0.04, 1, 0.94])
    plt.savefig(save_path, dpi=180)
    plt.close()


def make_gif(frame_paths, gif_path, duration_ms=1300):
    """
    将多张 PNG 帧合成为 GIF。
    """
    images = []

    for frame_path in frame_paths:
        image = Image.open(frame_path).convert("P")
        images.append(image)

    images[0].save(
        gif_path,
        save_all=True,
        append_images=images[1:],
        duration=duration_ms,
        loop=0
    )


def main():
    script_dir = os.path.dirname(os.path.abspath(__file__))
    project_dir = os.path.dirname(script_dir)

    results_dir = os.path.join(project_dir, "results")
    frames_dir = os.path.join(results_dir, "demo_frames")
    os.makedirs(frames_dir, exist_ok=True)

    gif_path = os.path.join(results_dir, "task2_audio_demo.gif")

    audio_stages = [
        {
            "title": "Original Audio",
            "description": "Original mono audio after channel conversion and normalization.",
            "audio_path": os.path.join(
                results_dir,
                "step01_read_audio",
                "04_original_mono_audio.wav"
            ),
            "frame_name": "01_original_audio.png"
        },
        {
            "title": "Noisy Audio",
            "description": "Gaussian white noise is added to the original audio. Noise level = 0.03.",
            "audio_path": os.path.join(
                results_dir,
                "step02_add_noise",
                "01_noisy_audio.wav"
            ),
            "frame_name": "02_noisy_audio.png"
        },
        {
            "title": "Denoised Audio",
            "description": "Frequency-domain threshold denoising is applied. SNR improves from 13.70 dB to 15.71 dB.",
            "audio_path": os.path.join(
                results_dir,
                "step03_denoise",
                "01_denoised_audio.wav"
            ),
            "frame_name": "03_denoised_audio.png"
        },
        {
            "title": "Low-pass Filtered Audio",
            "description": "Ideal low-pass filter keeps 0 Hz to 1000 Hz and removes high-frequency components.",
            "audio_path": os.path.join(
                results_dir,
                "step04_lowpass",
                "01_lowpass_audio.wav"
            ),
            "frame_name": "04_lowpass_audio.png"
        },
        {
            "title": "Band-pass Filtered Audio",
            "description": "Ideal band-pass filter keeps 300 Hz to 3400 Hz, preserving the main speech band.",
            "audio_path": os.path.join(
                results_dir,
                "step05_bandpass",
                "01_bandpass_audio.wav"
            ),
            "frame_name": "05_bandpass_audio.png"
        },
        {
            "title": "High-pass Filtered Audio",
            "description": "Ideal high-pass filter keeps 1000 Hz to 24000 Hz and suppresses low-frequency components.",
            "audio_path": os.path.join(
                results_dir,
                "step06_highpass",
                "01_highpass_audio.wav"
            ),
            "frame_name": "06_highpass_audio.png"
        }
    ]

    print("========== Task2 Step 07：生成音频处理 Demo GIF ==========")
    print("项目目录：", project_dir)
    print("帧图像输出目录：", frames_dir)
    print("GIF 输出路径：", gif_path)

    frame_paths = []

    for stage in audio_stages:
        audio_path = stage["audio_path"]
        frame_path = os.path.join(frames_dir, stage["frame_name"])

        print("-" * 60)
        print("当前阶段：", stage["title"])
        print("音频路径：", audio_path)
        print("音频是否存在：", os.path.exists(audio_path))

        if not os.path.exists(audio_path):
            print("错误：缺少音频文件，请先完成前面的 Task2 步骤。")
            return

        sample_rate, audio = load_audio(audio_path)

        plot_waveform_and_spectrum(
            audio=audio,
            sample_rate=sample_rate,
            title=stage["title"],
            description=stage["description"],
            save_path=frame_path
        )

        frame_paths.append(frame_path)
        print("帧图像已保存：", frame_path)

    make_gif(frame_paths, gif_path, duration_ms=1300)

    print("=" * 60)
    print("Task2 音频处理 Demo GIF 已生成：", gif_path)
    print("可以在 README.md 中使用以下 Markdown 插入：")
    print("![Task2 Audio Processing Demo](results/task2_audio_demo.gif)")
    print("Step 07 完成。")


if __name__ == "__main__":
    main()