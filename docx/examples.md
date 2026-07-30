# 示例

**文档语言：** 简体中文（默认）| [English](examples.en.md)

[返回 README](../README.md)

## GAN 手写数字生成示例

`example/gan-handwritten-digits/gan-handwritten-digits.drawio` 展示了
`research-draw` 的两阶段工作流：先创建科研插图风格的栅格参考图，再临摹为
可编辑的 draw.io 图元，随后导出预览并进行多轮严格视觉对比。

Codex 输入：

```text
使用$research-draw 帮我绘制一个使用GAN进行手写数字生成的图，科研风格
```

输入参考图：

![GAN handwritten digit reference](../assets/reference-images/gan-handwritten-digits-reference.png)

中间 skill 执行流程：

1. `research-draw` 先建立科学信息、拓扑结构、视觉词汇、输出契约和一致性循环要求。
2. `imagegen` 生成栅格参考图；该图只作为构图和几何参考，不嵌入最终 draw.io。
3. `draw-science` 将参考图重建为可编辑 draw.io 模块：latent-noise 表格、
   generator 层、generated/real digit tiles、discriminator 层、probability mini-chart
   和虚线 loss-feedback 路由。
4. `qa_drawio.py` 检查 `.drawio` 源文件。结果：
   `OK XML parsed; vertices=99 edges=16 warnings=0`。
5. `export_drawio_preview.py` 通过 draw.io Desktop CLI 导出 PNG 和 SVG 预览。
6. `compare_drawio_reference.py` 进行了三轮严格栅格对比，输出 metrics、tile mismatch
   CSV、region mismatch CSV、heatmap、foreground overlay 和 side-by-side 图。

最终可编辑输出预览：

![GAN handwritten digit draw.io output](../example/gan-handwritten-digits/exports/gan-handwritten-digits.png)

严格对比证据：

![GAN strict comparison side by side](../example/gan-handwritten-digits/comparison-final/side-by-side.png)

像素差异热图：

![GAN strict comparison diff heatmap](../example/gan-handwritten-digits/comparison-final/diff-heatmap.png)

前景重叠检查：

![GAN strict comparison foreground overlay](../example/gan-handwritten-digits/comparison-final/foreground-overlay.png)

最终产物：

- 可编辑源文件：
  `example/gan-handwritten-digits/gan-handwritten-digits.drawio`
- PNG 预览：
  `example/gan-handwritten-digits/exports/gan-handwritten-digits.png`
- SVG 预览：
  `example/gan-handwritten-digits/exports/gan-handwritten-digits.svg`
- 临摹记录：
  `example/gan-handwritten-digits/trace-notes.md`
- 严格对比报告：
  `example/gan-handwritten-digits/comparison-final/comparison-report.json`

最终严格对比状态为 `not passed`：剩余最大差异区域是 `Real digits`，最终指标为
`mae=17.6241`、`ssim=0.7582`、`foreground_iou=0.7678`、`edge_iou=0.0764`、
`worst_tile_mae=105.0931`。这个示例保留 QA 证据，用于明确展示剩余差异，而不是
把未通过的严格像素对比包装成已经完成。
