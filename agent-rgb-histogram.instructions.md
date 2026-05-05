# Agent Skill: RGB Histogram Dataset Analysis

## 目标
实现一个独立的 Python agent skill，用于统计图像数据集 R、G、B 三个通道的直方图分布，并提供验证用例确认结果正确。

## 功能要求
1. 支持从目录递归收集图片文件路径。
2. 支持统计任意数量图片的 RGB 直方图分布，默认 `bin_count=256`。
3. 输出三个通道的计数向量，并能返回像素总数。
4. 可处理常见图像文件格式，如 `.jpg`, `.jpeg`, `.png`, `.bmp`, `.tif`, `.tiff`。
5. 适配 `conda activate Python` 环境下运行。

## 实现任务
1. 在 `rgb_histogram_skill/src/rgb_histogram_skill/rgb_histogram.py` 中实现：
   - `collect_image_paths(root_path, extensions=None)`
   - `compute_rgb_histograms(image_paths, bin_count=256)`
   - `DatasetRGBHistogram` 类，包含 `from_directory`、`total_pixels`、`to_dict` 等辅助方法。
2. 在 `rgb_histogram_skill/tests/test_rgb_histogram.py` 中实现验证：
   - 使用临时目录创建已知 RGB 像素值的测试图片。
   - 验证 `collect_image_paths` 能正确收集图片路径。
   - 验证 `compute_rgb_histograms` 得到期望的直方图计数。
   - 验证 `DatasetRGBHistogram.total_pixels()` 与像素总数一致。
   - 验证 `plot_rgb_histogram` 可保存直方图可视化结果。
3. 在 `rgb_histogram_skill/src/rgb_histogram_skill/__init__.py` 中导出核心接口。

## 验证方法
- 激活环境：`conda activate Python`
- 进入项目目录：`cd d:\wangld\claude_test\rgb_histogram_skill`
- 安装依赖：`python -m pip install -r requirements.txt`
- 运行测试：`python -m unittest discover -s tests`
- 运行工程：`python run.py --dataset d:\\path\\to\\images --output rgb_histogram.png --no-show`
- 或安装可执行包：`pip install -e .` 后运行 `python -m rgb_histogram_skill --dataset ...`

## 期望结果
- `red`, `green`, `blue` 三个通道的计数长度均为 `bin_count`。
- 三个通道计数之和等于图片像素总数。
- 对于多图像目录，统计结果为所有图片像素计数的累加。
