# StudyMate 学习工作区

这个仓库就是本机 `~/StudyMate` 目录本身——StudyMate 插件（`@yunmiao/studymate`）的全部学习状态都在 `.learning/` 里：

```
.learning/
├── MEMORY.yaml                 # 跨科目的学习者记忆（我是谁 / 教学偏好 / 学习习惯 / 积累）
└── subjects/dsp/               # 科目：数字信号处理
    ├── subject.yaml            # 科目定义
    ├── MISSION.md curriculum.yaml progress.yaml
    ├── lessons/                # 每课正文 + 随堂测（*.quiz.json）
    ├── attempts/               # 每次答题记录
    ├── sources/                # 抓取下来的权威正文（JOS 教材等）
    ├── assets/img/             # 配图池 + 生成脚本
    ├── learning-records/ misconceptions.yaml GLOSSARY.md RESOURCES.md
    └── reference/              # 课件、试卷、习题答案（md 转写 + nas/ 原始 PDF）
```



## 数字信号处理

[课程对照表](.learning/subjects/dsp/课程对照.md)列出 17 课的讲义、伴读页和老师的讲次。前 16 课按授课先后排列，保留[全课复习](.learning/subjects/dsp/lessons/0016-dsp.review.md)作为第 16 课。老师第 14、23 次习题课与实验课暂不编号。

[第 17 课](.learning/subjects/dsp/lessons/0017-dsp.final-practice.md)按页讲解[期末练习题 1](.learning/subjects/dsp/reference/nas/期末练习题1.pdf)和[期末练习题 2](.learning/subjects/dsp/reference/nas/期末练习题2.pdf)。下载仓库后，用浏览器打开[可视化导读](DSP可视化导读.html)或[第 17 课伴读页](.learning/subjects/dsp/reference/第17课-可视化.html)，展开「按原题找图」即可按页查找。

## 换一台电脑怎么用

前置：新机器上有你的 GitHub SSH key（本仓库是私有的，用 SSH 拉）。

```bash
# 1) 装 DSH，并在 DSH 里安装 StudyMate 插件（或让安装器一并把工作区指过来）
npx -y @yunmiao/studymate@latest install --workspace ~/StudyMate

# 2) 把学习工作区放到 ~/StudyMate
git clone git@github.com:Syzigrain/StudyMateLessons.git ~/StudyMate

# 如果 ~/StudyMate 已被安装器建出来（非空），改成：
#   git clone git@github.com:Syzigrain/StudyMateLessons.git /tmp/sm
#   cp -a /tmp/sm/. ~/StudyMate/ && rm -rf /tmp/sm
```

3) 核对 `~/.dsh/studymate-config.yaml` 里的 `workspace` 指向新机器的 `/home/<用户名>/StudyMate`（用户名不同时改这一行）。
4) 打开 DSH 的 StudyMate 面板：科目 `dsp`、课表、进度、错题应当原样出现，从上次的课继续。

## 不进仓库的东西

- `~/.dsh/studymate-config.yaml`、`~/.dsh/studymate/`（`reach/`、`tasks/`）、`~/.dsh/studymate-notes/`：这些是插件在本机的装机状态与笔记库，属于机器级配置，不随工作区走。
- `export/`：离线导出页，在需要时用 `studymate export` 重新生成。

## 注意

- 工作区里的 `assets/img/gen/*.py` 是配图生成脚本，脚本里写死了本机的绝对路径（`/home/syzigrain/...`），换机后若要重跑这些脚本需自行改路径；不影响插件读写。
- 原始课件/试卷在 `reference/nas/`，共约 340MB，首次 clone 会慢一些。
