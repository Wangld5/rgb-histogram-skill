# RGB Histogram Skill

一个可执行的 Python 工程，用于统计图像数据集的 R/G/B 三个通道直方图，并支持可视化输出。

## 结构说明

- `src/rgb_histogram_skill/`：核心包代码
- `tests/`：单元测试
- `run.py`：直接运行的脚本入口
- `pyproject.toml`：包配置
- `requirements.txt`：依赖列表

## 安装依赖

```powershell
conda activate Python
python -m pip install -r requirements.txt
```

## 运行测试

```powershell
conda activate Python
cd d:\wangld\claude_test\rgb_histogram_skill
python -m unittest discover -s tests
```

## 运行命令行示例

```powershell
python run.py --dataset d:\path\to\images --output rgb_histogram.png --no-show
```

## 直接作为包运行

```powershell
python -m rgb_histogram_skill --dataset d:\path\to\images --output rgb_histogram.png --no-show
```
