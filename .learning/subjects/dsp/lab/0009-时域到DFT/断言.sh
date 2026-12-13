#!/bin/sh
# ─────────────────────────────────────────────────────────────────────────
# StudyMate · lab 断言（实验一：时域到 DFT 纸面验收）——只回事实
#
# 出题角色填的就是这一个文件：判据全在这下面，**框架照抄骨架**。
# 参数由 `check.sh` 原样递过来：$1 任务目录、$2 作答目录、$3 探针目录。
#
# 这一课的判据是**确定性核对**：学生把每小问的结果写进 `答案 1a：` 这类标记行，
# 本脚本把那行取出来做归一化（去空白、全角标点转半角、去花括号、统一负号），
# 再与参考解的关键值逐一对照。`过程` 那一片只核对「写了没有」（≥1 行非空）。
#
# 每一格只印两种事实：**作答里读到**什么、**对不上**时缺哪一项。
# 读不到、对不上就让本脚本的退出码非零：那只说明「这一格此刻立不住」，
# 是不是判学生没过，由跑手记下的事实与总控按 layered-practice 第五节的三档看。
#
# 断言写成 POSIX sh（入口用 `sh` 跑它）；取值与归一化交给 awk——「证据」里那条命令
# 仍只是 `sh check.sh`。变量名一律 ASCII：`sh` 认不得中文变量名。
# ─────────────────────────────────────────────────────────────────────────
set -u

TASK=$1
ANSWERS=$2
PROBES=$3
CODE=0

printf '── 断言 · 事实 ──\n'

# ── 第 1 格：配分表（现场加总，不写死 100）──────────────────────────────
RUBRIC=$PROBES/配分表.txt
if [ -f "$RUBRIC" ]; then
  TALLY=$(awk 'BEGIN { n = 0; s = 0 }
    /^[[:space:]]*#/ { next }
    NF >= 2 { n++; s += $NF }
    END { printf "%d %d", n, s }' "$RUBRIC")
  BLOCKS=${TALLY%% *}
  TOTAL=${TALLY##* }
  printf '配分表 %s：%s 块、合计 %s 分\n' "$RUBRIC" "$BLOCKS" "$TOTAL"
  if [ "$BLOCKS" != "5" ]; then
    printf '块数读出来是 %s（不是 5）\n' "$BLOCKS"
    CODE=1
  fi
  if [ "$TOTAL" != "100" ]; then
    printf '合计读出来是 %s 分（不是 100）\n' "$TOTAL"
    CODE=1
  fi
else
  printf '配分表不在：%s\n' "$RUBRIC"
  CODE=1
fi

# ── 第 2 格：作答纸在不在 ───────────────────────────────────────────────
SHEET=$ANSWERS/作答.md
if [ ! -f "$SHEET" ]; then
  printf '作答纸不在：%s（这一格空着，下面的逐题核对无从谈起）\n' "$SHEET"
  exit 1
fi
printf '作答纸：%s（%s 行）\n' "$SHEET" "$(wc -l < "$SHEET" | tr -d '[:space:]')"

# ── 第 3 格：答案行空着、没步骤、对不上的，逐格如实印 ──────────────────
awk '
BEGIN {
  split("1a 1b 2a 2b 3a 3b 4a 4b 5a 5b", ORD, " ")
  nsl = 10
  cur = ""; curkind = ""
}
# ── 归一化：空白去掉、全角标点转半角、花括号与反斜杠去掉、负号统一成 - ──
function norm(s,   t) {
  t = s
  gsub(/[ \t\r\n]/, "", t)
  gsub("　", "", t)
  gsub("\\$", "", t)
  gsub(/[{}\\]/, "", t)
  gsub("，", ",", t); gsub("、", ",", t)
  gsub("；", ";", t); gsub("：", ":", t)
  gsub("−", "-", t); gsub("–", "-", t); gsub("－", "-", t)
  gsub("（", "(", t); gsub("）", ")", t)
  gsub("＝", "=", t); gsub("≤", "<=", t)
  return tolower(t)
}
function req(n, tok, label) {
  if (index(n, tok) == 0) { BAD = 1; MISS = MISS "　缺「" label "」" }
}
function reqany(n, a, b, label) {
  if (index(n, a) == 0 && index(n, b) == 0) { BAD = 1; MISS = MISS "　缺「" label "」" }
}
function reqany3(n, a, b, c, label) {
  if (index(n, a) == 0 && index(n, b) == 0 && index(n, c) == 0) { BAD = 1; MISS = MISS "　缺「" label "」" }
}
# ── 逐格的关键值（都要能对上；同一格的几种写法都给出来）────────────────
function check(slot, n) {
  BAD = 0; MISS = ""
  if (slot == "1a") {
    req(n, "3,5,-1,11,0,-2", "卷积结果的六个样点")
  } else if (slot == "1b") {
    req(n, "4,-2,2,-1,3,0", "循环移位那六个值")
    req(n, "2,-2,4,0,3,-1", "循环反转那六个值")
  } else if (slot == "2a") {
    reqany3(n, "x(e^j0)=2", "x(1)=2", "ω=0处=2", "X(e^{j0})=2")
    reqany3(n, "x(e^jπ)=4", "x(-1)=4", "ω=π处=4", "X(e^{jπ})=4")
    reqany(n, "6π", "6pi", "积分=6π")
  } else if (slot == "2b") {
    req(n, "能", "「能」这个判断")
    req(n, "3,1,-1", "x[n] 的三个值")
    req(n, "1,1,1", "偶部 x_ev[n] 的三个值")
  } else if (slot == "3a") {
    req(n, "500hz", "折叠频率 500 Hz")
    req(n, "-300", "1700 Hz 折回后的 −300 Hz")
    req(n, "3cos(0.3πn)-2sin(0.6πn)-4cos(0.8πn)", "采样后的 x[n] 表达式")
  } else if (slot == "3b") {
    req(n, "2560hz", "抗混叠截止 2560 Hz")
    req(n, "10hz", "谱线间隔 10 Hz")
    req(n, "8hz", "频率分辨率 8 Hz")
    req(n, "5hz", "补零到 1024 点后的间隔 5 Hz")
  } else if (slot == "4a") {
    reqany(n, "j0.8", "0.8j", "极点 ±j0.8")
    reqany3(n, "50/9", "5.56", "5.556", "H(e^{jπ/2}) 的值")
    req(n, "带通", "滤波器类型")
  } else if (slot == "4b") {
    req(n, "0.6", "极点 0.6")
    reqany(n, "1.25", "5/4", "H(e^{jπ})=1.25")
    req(n, "高通", "滤波器类型")
    req(n, "稳定", "稳定性判断")
  } else if (slot == "5a") {
    req(n, "6,6+2j,-2,6-2j", "4 点 DFT 的四个值")
  } else if (slot == "5b") {
    req(n, "-3,11,-2,14", "4 点循环卷积的四个值")
    req(n, "7", "线性卷积所需的最少点数 7")
  }
  return BAD
}
# ── 读标记行：`过程 1a：` / `答案 1a：`，答案行后面的正文归这一格 ────────
{
  line = $0
  kind = ""
  if (line ~ /^[ \t]*过程[ \t]*[0-9][a-z][ \t]*[：:]/) {
    kind = "过程"
    sub(/^[ \t]*过程[ \t]*/, "", line)
  } else if (line ~ /^[ \t]*答案[ \t]*[0-9][a-z][ \t]*[：:]/) {
    kind = "答案"
    sub(/^[ \t]*答案[ \t]*/, "", line)
  } else if (line ~ /^[ \t]*#/) {
    cur = ""; curkind = ""
    next
  }
  if (kind != "") {
    slot = substr(line, 1, 2)          # 形如 1a，纯 ASCII，按字节取也安全
    text = substr(line, 3)
    sub(/^[ \t]*[：:]?[ \t]*/, "", text)
    cur = slot; curkind = kind
    seen[slot] = 1
    if (kind == "答案") { ans[slot] = text }
    else { stepn[slot] = 0 }
    next
  }
  if (cur == "") next
  if (curkind == "过程") {
    if (line ~ /[^ \t]/) stepn[cur]++
    next
  }
  # 答案：标记行没写完就接着读下面的行，直到下一个标记或标题
  if (line ~ /^[ \t]*$/) next
  if (ans[cur] == "") ans[cur] = line
  else ans[cur] = ans[cur] " " line
}
END {
  fail = 0
  for (i = 1; i <= nsl; i++) {
    s = ORD[i]
    if (!seen[s]) {
      printf "标记不在：过程 %s、答案 %s 这两行没找到\n", s, s
      fail++
      continue
    }
    a = (s in ans) ? ans[s] : ""
    st = (s in stepn) ? stepn[s] : 0
    if (a == "") printf "答案 %s：这一格还空着\n", s
    else printf "答案 %s 读到：%s\n", s, a
    printf "过程 %s 读到：%d 行非空\n", s, st
    if (a == "") { fail++; continue }
    if (st < 1) { printf "过程 %s：一行关键步都没有\n", s; fail++ }
    n = norm(a)
    if (check(s, n)) { printf "对不上 %s：%s\n", s, MISS; fail++ }
  }
  if (fail == 0) printf "十格：答案与过程逐格都对上了\n"
  exit (fail == 0 ? 0 : 1)
}
' "$SHEET"
AWS=$?
if [ "$AWS" -ne 0 ]; then
  CODE=1
fi

exit "$CODE"
