# sgip（AutoDL 中转）

让 AutoDL 上的机器自己来 GitHub 取任务、把结果传回来。适合连不上机器网页、只有手机的情况。

## 怎么工作
- 机器上的 `relay.sh` 每 30 秒拉一次这个仓库。
- `jobs/` 里出现新文件就执行：
  - `*.sh`：在机器上跑这段命令（最长 15 分钟），输出存到 `results/<任务名>/log.txt`。
  - `*.json`：当作 ComfyUI 的 API 格式工作流，提交给本机 ComfyUI（自动找 6006/8188/6008 端口），等出片，把输出文件存到 `results/<任务名>/`。
- 做完写 `results/<任务名>/done`，然后提交并推回 GitHub。
- 开机时写一份 `results/_status.txt`（显卡、ComfyUI 端口、硬盘），用来确认中转活着。

## 认证
只用部署密钥（Deploy key），只对这一个仓库有效。机器上生成密钥，公钥加到仓库 Settings → Deploy keys，勾 Allow write access。私钥只留在机器上，不要发给任何人。

## 第一次（在机器的 JupyterLab 终端里）
粘贴 `bootstrap.sh` 的全部内容并回车。它会生成密钥、打印公钥、等你加好 Deploy key，然后自动下载仓库并启动中转。

## 以后每次开机
```
bash /root/sgip/start.sh
```
重复运行没关系，已在运行就不会再开一份。

## 注意
- 这个仓库能让机器执行命令，所以必须保持私有，不要加别人当协作者。
- 单个结果文件超过 95MB 会跳过（GitHub 不收）。
- 日志：机器上的 `/root/autodl-relay.log`。
