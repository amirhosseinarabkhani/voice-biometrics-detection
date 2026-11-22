"""Rebuild the Colab working directory from the archives on Drive. Safe to re-run; skips what is already there.

On a fresh Colab runtime (after a disconnect or usage limit):
    from google.colab import drive; drive.mount('/content/drive')
    !cd /content/drive/MyDrive/voice-biometrics-detection && python -m vbd.bootstrap
Nothing is downloaded again: all archives are read from data/raw on Drive."""
import glob, os, shutil, subprocess, sys, time

ROOT = "/content/drive/MyDrive/voice-biometrics-detection"
RAW, W = f"{ROOT}/data/raw", "/content/work"


def log(*a): print(time.strftime("%H:%M:%S"), *a, flush=True)


def sh(cmd): subprocess.run(cmd, shell=True, check=True)


def main(with_noise=True):
    os.makedirs(W, exist_ok=True)
    try:
        import speechbrain, soxr  # noqa
    except ImportError:
        sh(f"{sys.executable} -m pip -q install speechbrain soundfile soxr"); log("pip packages installed")
    if len(glob.glob(f"{W}/cv_fa/*/*.mp3")) < 85000:
        os.makedirs(f"{W}/cv_fa", exist_ok=True)
        for sp in ["train", "dev", "test", "other"]:
            sh(f"tar -xf {RAW}/cv22_fa/fa_{sp}_0.tar -C {W}/cv_fa"); log("extracted common voice", sp)
    if with_noise and not os.path.isdir(f"{W}/RIRS_NOISES/simulated_rirs"):
        sh(f"unzip -q -o {RAW}/rirs_noises.zip -d {W}"); log("extracted RIRS_NOISES")
    if with_noise and not os.path.isdir(f"{W}/musan/noise"):
        sh(f"tar -xzf {RAW}/musan.tar.gz -C {W}"); log("extracted MUSAN")
    if os.path.exists(f"{ROOT}/tools/ffmpeg") and not os.path.exists(f"{W}/ffmpeg_static"):
        shutil.copy(f"{ROOT}/tools/ffmpeg", f"{W}/ffmpeg_static"); os.chmod(f"{W}/ffmpeg_static", 0o755); log("static ffmpeg ready")
    log("BOOTSTRAP_DONE")


if __name__ == "__main__":
    main()
