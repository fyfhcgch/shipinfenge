# 视频切割工具

一个基于Python的视频切割工具，支持将MP4视频文件分割为多个片段。

## 功能特性

1. **等长分割**：将视频平均切割为用户自定义数量的等长视频片段
2. **自定义分割**：按照用户设定的时间点将视频分割为多个自定义长度的视频片段

## 环境依赖

- Python 3.6+
- OpenCV
- FFmpeg

## 安装

1. 安装Python依赖：

```bash
pip install -r requirements.txt
```

2. 安装FFmpeg：

- Windows: 从 https://ffmpeg.org/download.html 下载并安装
- macOS: `brew install ffmpeg`
- Ubuntu/Debian: `sudo apt update && sudo apt install ffmpeg`

确保 `ffmpeg` 命令在系统路径中可用。

## 使用方法

### 等长分割模式

将视频分割为指定数量的等长片段：

```bash
python video_cutter.py input.mp4 -n 5 -o output_directory
```

这会将 `input.mp4` 分割为5个等长的片段，保存在 `output_directory` 目录中。

### 自定义分割模式

按照指定时间点分割视频：

```bash
python video_cutter.py input.mp4 -t 0 30 60 120 -o output_directory
```

这会按照时间点 0s, 30s, 60s, 120s 分割视频，创建3个片段：
- 片段1: 0s - 30s
- 片段2: 30s - 60s
- 片段3: 60s - 120s

时间点支持多种格式：
- 秒数: `30`, `60.5`
- 分秒格式: `1:30` (表示1分30秒)
- 时分秒格式: `1:30:00` (表示1小时30分钟)

## 输出文件

分割后的视频片段将保存在指定的输出目录中，文件名格式为：
- 等长分割: `原文件名_part_01.mp4`, `原文件名_part_02.mp4`, ...
- 自定义分割: `原文件名_segment_01.mp4`, `原文件名_segment_02.mp4`, ...