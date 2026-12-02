# 课程视频分析工具

把课程录像转成结构化素材的脚本集：抽帧、PPT 画面提取、文本整理，配套一个模型调用脚本。

> 个人项目归档：代码由本机工程整理而来，数据集 / 模型权重 / 虚拟环境 / 密钥均未包含。

## 目录结构

```
├── .git/
├── .gitignore
├── dl_model.py
├── extract.py
├── extract2.py
├── frames_probe.py
├── ppt_frames.py
├── ppt_frames2.py
├── probe2.py
├── README.md
├── sheets.py
├── sheets2.py
├── transcribe.py
├── transcribe_chunks.py
├── transcribe_new.py
├── transcribe_sv.py
├── transcribe_sv_seg.py
├── txt/
```

## 运行

`pip install opencv-python` 等，见 README

## 说明

- 归档时只保留源码与小型配置 / 文档，大文件（数据、权重、视频）已排除。
- 原始 README（如有）保留为 `README.original.md`，其中的本机绝对路径仅作参考。
