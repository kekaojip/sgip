# 用 GitHub 渲整集动画（给接手的 Claude 看）

2026-12-17 测通：第 5 集 8287 帧，拆 18 段，约 9 分钟（本机要 30～50 分钟）。10 秒以内的试片在本机渲更快，整集才走这里。

1. 用 add_repo 以 push 权限挂上 kekaojip/sgip，克隆后 `git fetch --depth 1 origin render && git checkout -b render FETCH_HEAD`。只动 render 分支，不动 main。
2. 片子代码放 `render/片名/`（圆头小人引擎的现成样板是 `render/film/`）。命令要能只渲一段：收起帧、止帧、输出名（不带后缀），写出 `输出名.mp4`；任何一帧都能单独渲，随机数用固定种子。把本机已画好的 `T_*.png` 贴图一起提交，不然每台机器都要重画，会慢几分钟。不要提交 r3.so。
3. 先在本机抽帧检查，都对了再上传。每渲一集约用 60～90 分钟额度，每月免费 2000 分钟。
4. 改 `render/job.json`：name 片名；dir 代码目录；cmd 如 `python3 film5.py seg {a} {b} {o}`；from/to 起止帧（不含 to）；parts 段数，最多 18；clean 要不要无字版（片子要自己写出 `输出名_clean.mp4`）；env 环境变量。
5. 提交并 push。只有改了 job.json 才会开渲，而且它要在最后一次提交里。
6. `WAIT=560 bash render/get.sh 输出.mp4` 等结果并拼好；返回「还没好」就再跑一次。出错会直接打印日志。成片在 render-out 分支，每次渲染会覆盖上一次，及时取走。
7. 取回后核对帧数，抽看画面，再配音效和音乐。

Linux 机器已装 ffmpeg、rsvg-convert、gcc、numpy、opencv、Pillow、Noto CJK Black 字体。要别的工具（比如 Node、Chrome）就改 `.github/workflows/render.yml` 的「装工具」。

风险：GitHub 条款不许用 Actions 做与仓库项目无关的事，渲片算不算有点模糊，用户知道并选择用它。别滥用，别空跑。
