# 制作源码

本目录保存实际工作区中的 Python、Shell 和 LilyPond 源码。`ashes.py`、`engrave.py`、`interpretation.py`、`perform.py`、`room.py` 对应第一乐章。`ii/` 是第二乐章的作曲、制谱、音色渲染、混音及检查程序。`sheet/` 是第一乐章制谱源文件。`extra/`、`trem/`、`fetch.py`、`prepare.py`、`tracking.py` 用于下载或处理样本。

## 运行条件和限制

需要 Python 3、NumPy、SciPy、SoundFile、lxml、PyMuPDF、mido、Verovio、Pillow，以及 LilyPond 2.24.3、FFmpeg 和所用 CJK 字体。实际需求因运行哪一脚本而异。工作脚本含特定工作目录、`/workspace` 路径、已有的中间文件与调用参数，不能保证在全新机器一键运行。

完整的采样库、预处理后的 WAV / NPZ、第三方下载内容和大型中间文件未随源码提交。请根据成品目录中的音源署名文件取得材料并遵守许可。部分脚本会下载文件或覆盖本地生成结果，请先阅读。这里保存的脚本是实际制作记录，并非经过重构的发行包。
