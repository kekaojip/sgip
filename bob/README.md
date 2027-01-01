# 用 Bob 算碰撞，接进末世地堡画风
Bob（github.com/Bndrwe/bob，MIT）只算物理，不出画面：`wuli.py bob路径 输出.js` 写脚本、跑 Bob、把每件东西每帧的位置转角抽成 js，`moshi/pian/film.js` 照着摆。
- 碰撞瞬间才开始算，之前停在第 0 帧，所以没钉住的木箱不会先塌。
- 木箱用散木条拼，撞上自己散架；Bob 的东西不会断裂。
- 慢动作：每秒算 120 帧，film.js 里把时间放慢就行。
