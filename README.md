# Dev Lite

一个面向 Codex 的轻量开发技能。小工具直接做，改老项目先找影响面，修完用实际结果验收。只注册 `$dev-lite` 一个入口，断连、旧数据兼容、性能和审查的细节按需读取。无需安装上游技能、启动服务或配置密钥。

## 试用

在 Codex 中点名 `$dev-lite`，也可以直接描述开发任务。技能说明使用中文，回复跟随用户语言。

| 你可以这样说 | 应看到的结果 |
| --- | --- |
| `$dev-lite 给导出表中间加一列，旧导入器会读错吗？只分析。` | 指出具体读写位置、受影响的旧数据和验证条件，保持文件不变。 |
| `$dev-lite 修复采样值为 0 时显示上次读数的问题，跑离线回归。` | 先让零值案例失败，再修正缺失值判断，验证零值、空值和正常值。 |
| `$dev-lite 比较缓存改动前后的导出速度，不能丢记录。` | 先比内容、行数与错误，再用相同输入测耗时及波动。 |
| `$dev-lite 只帮我把“重连更稳定”改成可验收的任务描述。` | 给出断连、重试、迟到响应与恢复的观察点，缺少的限值列为待定。 |

## 在另一台电脑安装

有 Git 即可。下面的命令在 PowerShell、Bash 或 zsh 中都可运行。使用自定义 `CODEX_HOME` 时，将路径中的 `$HOME/.codex` 换成该目录。若目标目录已有内容，先核对来源并保留自己的修改。

```sh
git clone https://github.com/Sylar011/dev-lite.git "$HOME/.codex/skills/dev-lite"
```

新开一个 Codex 会话，输入 `$dev-lite`。每台电脑只需克隆一次。已有副本需要更新时，先确认工作区干净、远端指向本仓库，再运行下面的命令。

```sh
git -C "$HOME/.codex/skills/dev-lite" status --short
git -C "$HOME/.codex/skills/dev-lite" remote get-url origin
git -C "$HOME/.codex/skills/dev-lite" pull --ff-only origin main
```

有本地修改或分叉时先停下处理，勿强制覆盖。个人习惯放在自己的 `AGENTS.md` 或项目规则中。只想离线使用时，复制 `SKILL.md` 和 `references/` 到同一个 `dev-lite` 目录即可。离线副本没有 Git 更新能力。

## 更新来源

[上游清单](upstream.json) 固定了三家仓库、参考提交、11 份技能文件及 3 份许可证的 Git 对象 ID。

| 参考项目 | 选取的做法 |
| --- | --- |
| [Matt Pocock · Skills](https://github.com/mattpocock/skills) | 先查事实再问决策，按可观察行为驱动测试，区分需求和规范两类审查。 |
| [DietrichGebert · Ponytail](https://github.com/DietrichGebert/ponytail) | 优先复用、少加依赖，改动范围服从正确性和维护成本。 |
| [Lauren Tan · pstack](https://github.com/cursor/plugins/tree/main/pstack) | 提炼任务、追踪隐含依赖、核实输出、用可执行检查防止旧错重现。 |

维护端每周检查选定文件。无关的仓库变动不触发发布。有改进时先比较原文、提炼适用规则，再验证行为并更新清单。授权变化、许可变化、原文件消失或工作区冲突时暂停发布。仓库没有安装钩子或后台任务，克隆不会复制维护者的定时任务。

可选检查使用 Python 3.9+ 标准库，在仓库根目录运行。默认离线，只检查入口、参考文件和版本清单结构。`--online` 只读访问公开 GitHub API 来比较文件版本，不下载或执行上游脚本。

```sh
python tools/check.py
python tools/check.py --online
```

退出码 `0` 表示所选检查通过，`3` 表示有上游差异待评估，`1` 表示读取失败或需要排查。结构检查不能代替实际任务验证。修改行为后，至少复测上表中相关任务和只读边界。

## 许可

[MIT](LICENSE)。这是独立整理的中文技能，保留三个参考项目的版权声明。
