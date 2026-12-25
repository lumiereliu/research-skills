# Research Skills

个人 Codex 科研工具库。四个 Skill 均保留 `policy.allow_implicit_invocation: false`，使用时在对话中显式输入对应名称。

| 调用 | 用途 |
| --- | --- |
| `$ab-research-ideas` | 调研论文、迁移研究因素 |
| `$save-idea` | 将选中的研究方向保存到个人 Ideas 目录 |
| `$bestpaper-writing` | 论文写作、示例检索和文稿检查 |
| `$insightpro` | 科研知识库检索与选题工具 |

## 新设备安装

准备 Git、Python 3.10+ 和有权读取此私有仓库的 GitHub 身份。以下克隆命令使用 SSH，也可以使用 GitHub 页面提供的 HTTPS 地址。将仓库放在长期保留的个人目录中。

```sh
git clone git@github.com:lumiereliu/research-skills.git
cd research-skills
```

Windows PowerShell（本地 NTFS）

```powershell
python install.py
```

macOS / Linux

```sh
python3 install.py
```

在运行 Codex 的主机上执行安装。安装器只用 Python 标准库及 Windows 自带 PowerShell，建立四个用户级目录链接。Windows 使用目录联接，macOS 和 Linux 使用符号链接。重复运行会跳过正确的链接。保留仓库目录，删除或移动它会导致链接失效。安装后新开 Codex 会话，必要时重启客户端。

- 检查安装可加 `--check`。标准测试用 `python3 test_install.py`，Windows 将 python3 换成 python。
- 若目标已有同名目录，默认停止。先核对本地改动，确认后使用 `--backup` 将原目录移到用户的 `.agents/research-skills-backup-*`。已有的其他链接需要手动核对。备份不在 Git 仓库内。
- 只有在获准的环境中导入个人仓库。容器重建后，若仓库在持久化目录，直接运行 `python3 /实际持久化路径/research-skills/install.py` 即可。若用户主目录未持久化，每次重建都要再运行一次。
- 安装器仅管理 Skills。Codex 会话、登录和科研数据另行管理。InsightPro 在线检索需要网络，本地 PDF 解析及绘图可能需另装对应 Python 包。

## 每台设备单独配置科研目录

`$save-idea` 先使用当次指定的路径，其次读取 Codex 所在环境的 `RESEARCH_HOME`，追加 `Ideas`。不设置时，Windows 已有 D 盘 Research 目录则沿用它，其他情况使用用户主目录下的 Research/Ideas。

Windows PowerShell 示例（对新启动的应用生效）

```powershell
[Environment]::SetEnvironmentVariable('RESEARCH_HOME','D:\Research','User')
```

macOS / Linux 示例（放入运行 Codex 的环境配置中，远端请检查登录 Shell）

```sh
export RESEARCH_HOME="$HOME/Research"
```

## 更新和维护

在仓库中运行 `git pull --ff-only` 获取更新，再执行安装命令。用户目录中的链接指向仓库源文件，编辑任意一处都会修改同一份内容。改动不会自动上传。先查看 `git status`、`git diff`，再按文件提交个人通用改动。不要提交凭据、会话、论文材料、实验记录或公司内部信息。

## 来源

保留本机安装版本和第三方资源。InsightPro 的许可见 [LICENSE](skills/insightpro/LICENSE)，原项目见 [InsightPro-plugins](https://github.com/liuhanzuo/InsightPro-plugins)。写作工具的归属与许可见 [NOTICE](skills/bestpaper-writing/NOTICE.md) 和 [基础许可](skills/bestpaper-writing/LICENSE-base-skill)。本仓库为二者补充了跨平台 Python 调用说明，保留本地手动调用设置。
