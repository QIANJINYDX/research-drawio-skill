# Examples

**Document language:** [简体中文](examples.md) | English

[Back to README](../README.en.md)

## GAN Handwritten Digit Generation

`example/gan-handwritten-digits/gan-handwritten-digits.drawio` demonstrates the
two-stage `research-draw` workflow: create a raster scientific reference image,
redraw it as editable draw.io primitives, export the draw.io preview, then run
strict visual comparison for multiple iterations.

Input used in Codex:

```text
使用$research-draw 帮我绘制一个使用GAN进行手写数字生成的图，科研风格
```

Reference image:

![GAN handwritten digit reference](../assets/reference-images/gan-handwritten-digits-reference.png)

Skill execution flow:

1. `research-draw` established the scientific message, topology, visual
   vocabulary, output contract, and consistency-loop requirement.
2. `imagegen` produced the raster reference image used only as a composition and
   geometry guide.
3. `draw-science` rebuilt the figure as editable draw.io modules:
   latent-noise table, generator layers, generated and real digit tiles,
   discriminator layers, probability mini-chart, and dashed loss-feedback route.
4. `qa_drawio.py` checked the `.drawio` source. Result:
   `OK XML parsed; vertices=99 edges=16 warnings=0`.
5. `export_drawio_preview.py` exported PNG and SVG previews with draw.io Desktop
   CLI.
6. `compare_drawio_reference.py` ran strict raster comparison for three recorded
   iterations, producing metrics, tile mismatch CSVs, region mismatch CSVs,
   heatmaps, foreground overlays, and side-by-side images.

Final editable output preview:

![GAN handwritten digit draw.io output](../example/gan-handwritten-digits/exports/gan-handwritten-digits.png)

Strict comparison evidence:

![GAN strict comparison side by side](../example/gan-handwritten-digits/comparison-final/side-by-side.png)

Pixel-difference heatmap:

![GAN strict comparison diff heatmap](../example/gan-handwritten-digits/comparison-final/diff-heatmap.png)

Foreground overlap audit:

![GAN strict comparison foreground overlay](../example/gan-handwritten-digits/comparison-final/foreground-overlay.png)

Final artifacts:

- Editable source:
  `example/gan-handwritten-digits/gan-handwritten-digits.drawio`
- PNG preview:
  `example/gan-handwritten-digits/exports/gan-handwritten-digits.png`
- SVG preview:
  `example/gan-handwritten-digits/exports/gan-handwritten-digits.svg`
- Trace notes:
  `example/gan-handwritten-digits/trace-notes.md`
- Strict comparison report:
  `example/gan-handwritten-digits/comparison-final/comparison-report.json`

Final strict-comparison status is `not passed`: the worst remaining mismatch is
the `Real digits` region, and the final strict metrics are `mae=17.6241`,
`ssim=0.7582`, `foreground_iou=0.7678`, `edge_iou=0.0764`, and
`worst_tile_mae=105.0931`. The example keeps those QA artifacts visible so the
remaining mismatch can be inspected rather than treated as a completed pixel
match.
