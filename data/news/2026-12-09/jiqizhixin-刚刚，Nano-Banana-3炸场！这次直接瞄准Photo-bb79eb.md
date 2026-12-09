# 刚刚，Nano Banana 3炸场！这次直接瞄准Photoshop？

- 来源：机器之心
- 时间：2026/12/09 10:20
- 链接：https://www.jiqizhixin.com/articles/2026-12-09

AI 生图终于不用反复「抽卡」了？

就在刚刚， 谷歌放出了新一代图像模型：Nano Banana 3。 官方称其为 「这是我们迄今为止最精准的图像模型」， 专为逐步编辑而打造，支持独立提取物体、将场景拆分为多个图层，以及生成透明背景。

从官方介绍来看，如果说前几代 Nano Banana 系列还在卷「画得有多像照片」，那么 Nano Banana 3 则直接掀翻了桌子：它不再把图像当作一锅乱炖的像素，而是赋予了 模型空间与结构理解力。

与其让 AI 一遍遍重新画图，不如让用户像使用专业设计软件一样，直接操纵图片中的每一个元素：点击一个物体，就能单独修改它的材质、颜色；一张已经生成好的图片，可以拆解成多个独立图层；海报上的文字可以直接改写，甚至连光影效果也能随之调整。

此外， 原生透明背景、最高 8K 超分辨率放大、可编辑 SVG 文件， 也都一并进入了 Nano Banana 3 的能力清单。

这或许意味着，AI 图像工具终于从「玩具级盲盒」，迈入了真正意义上的工业级非破坏性编辑时代……

这一次，压力似乎给到了传统设计软件。

Nano Banana 3 能够 识别图片中的独立物体及其像素边界， 用户只需点击、涂画或通过文字描述，就可以选中目标对象，单独调整其位置、材质和颜色，同时尽可能保留场景的其他部分。

例如，用户可以替换海报上的标题而不破坏原有排版，也可以移动商品，让模型自动调整相应的光线效果，甚至通过指定 HEX 色值修改某个物体的颜色。

不仅如此，Nano Banana 3 还可以将一张已经生成的平面图片拆分成多个可编辑图层，包括背景、物体和文字。

拆分过程中， 模型会自动补全原本被其他元素遮挡的部分。 对于需要进一步加工的设计素材，它还支持生成透明背景图片，方便用户提取主体、制作贴纸和图标。

通过 Gemini API 或 Google Flow， 用户可以生成分层 SVG 文件，其中的文字可以直接修改、调整样式或重新定位； 阴影、标签和反射等效果也能够根据场景变化进行适配。

除了编辑精度，Google 还对 连续编辑和主体一致性 做了改进，也增强了文字渲染与本地化能力，支持在现有图片中翻译文字，模型原生生成分辨率可达 1k 和 2k，并且可以进一步超分至 4k 或者 8k。

目前，Nano Banana 3 正逐步接入 Gemini、Google Flow 等自家产品，并向 Adobe、Figma Weave、Comfy 和 Unreal Engine 等创作工具扩展。对于开发者，相关能力也可以通过 Gemini API 调用。

Google 还表示，每张由 Nano Banana 3 生成或编辑的图片都会携带不可见的 SynthID 水印和 C2PA Content Credentials，供用户核验图片是否经过 AI 生成或编辑，以及追溯其来源和编辑历史。

Nano Banana 3 的编辑精度究竟能达到什么程度？

立马有人做了像素级测试。先生成一张咖啡馆图片，画面中包含咖啡杯、面包、植物和菜单等元素，随后用户要求模型仅修改咖啡杯的颜色。

对比修改前后的图片，测试人员发现，整张图片中仅有 1.2% 的像素发生了明显变化，其中有 99.8% 位于咖啡杯上。

不过，在图层拆分测试中，Nano Banana 3 暴露出了一个问题： 物体投射在桌面上的阴影没有被归入任何一个图层。 当拆分后的图层重新叠加时，画面的立体感有所减弱。

另一位测试者 Ramanpal Singh 则直接在一张客厅照片上用红笔标注了八处修改要求，并将图片交给 Nano Banana 3，输入的提示词只有一句：「执行这张图片上写明的修改。」

模型最终完成了全部八处修改。

不过，如果把关注点从编辑转回生成，Nano Banana 3 的表现似乎没有多大突破。

在 The Decoder 的测试中，Nano Banana 3 展现了强大的复杂指令遵循能力，但是横向对比下，Nano Banana Pro 生成的图片仍然更加自然、写实。

Nano Banana 3

Nano Banana Pro

而在 Nano Banana 3 自身强大的图片生成和编辑能力之外，其实还有一个值得注意的点，那就是此次谷歌对 Gemini 创作界面的重新设计，似乎在言明它想改变的， 不只是 AI 生图的效果，还有人们使用 AI 进行创作的方式。

而这个背后或许与一个人有关 ——Johnnie Manzari。

据报道，他曾在苹果工作 16 年，其中超过十年负责 iPhone 相机应用的设计。今年，他加入 Google DeepMind，担任杰出设计师，并 主导了此次 Gemini Images 新版创作界面的设计。

Manzari 用 iPhone 相机的发展历程来解释自己的设计理念：苹果并没有满足于让手机「能拍照」，而是持续提升拍摄质量与操作体验，让普通用户也能获得专业级的创作能力。他认为，AI 图像创作也应该经历类似的进化。

为此，谷歌重新设计了 Gemini Images 的创作界面，引入视觉灵感画廊和创作者风格模板，支持用户上传参考图、保存常用视觉风格。更重要的是，用户可以直接点击图片中的特定元素，再通过自然语言指令进行局部修改。他将这种能力称为 「Pixel-level Control」（像素级控制）。

这也解释了 Nano Banana 3 为何重点升级对象级编辑、图层拆分和多轮编辑能力。谷歌真正想推动的， 或许是让 AI 创作从「提示词驱动」转向「视觉交互驱动」……

那么你呢，如何看待 Nano Banana 3 的表现？上手实测了吗？欢迎在评论区留言、交流！

https://x.com/GoogleDeepMind/status/2130347348953845824

https://blog.google/innovation-and-ai/models-and-research/gemini-models/nano-banana-3/

https://www.theverge.com/tech/1051620/google-gemini-nano-banana-3-ai-image-generator

https://venturebeat.com/technology/googles-nano-banana-3-is-here-and-now-lets-you-spot-edit-ai-images-upscale-to-8k-and-export-svgs-via-api

https://www.wired.com/story/google-wants-ai-art-to-grow-up-and-hired-an-ex-apple-designer-to-lead-the-effort/
