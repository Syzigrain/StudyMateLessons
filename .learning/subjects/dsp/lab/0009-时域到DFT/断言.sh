#!/bin/sh
# ─────────────────────────────────────────────────────────────────────────
# StudyMate · lab 断言（实验一：时域到 DFT 纸面验收）——只回事实
#
# 出题角色填的就是这一个文件：判据全在这下面，**框架照抄骨架**。
# 参数由 `check.sh` 原样递过来：$1 任务目录、$2 作答目录、$3 探针目录。
#
# 这一课的判据是**确定性核对**：学生把每小问的结果写进 `答案 1a：` 这类标记行，
# 本脚本把那行取出来做归一化（去空白、全角标点转半角、统一负号），
# 再与参考解的各栏完整结果逐一对照。`过程` 那一片只核对「写了没有」（≥1 行非空）。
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

# ── 第 3 格：每小问先按分号分栏，再完整核对各栏 ──────────────────
awk '
BEGIN {
  total = split("1a 1b 2a 2b 3a 3b 4a 4b 5a 5b", ord, " ")
  for (i=1; i<=total; i++) valid[ord[i]]=1
}
function norm(t) {
  gsub(/　/, " ", t)
  # 空格不能把两个数拼成一个数。
  if (t ~ /[0-9.][[:space:]]+[0-9.]/) return "数值中有空格"
  gsub(/[[:space:]]/, "", t)
  gsub(/，|、/, ",", t); gsub(/；/, ";", t)
  gsub(/−|–|－/, "-", t); gsub(/（/, "(", t); gsub(/）/, ")", t)
  gsub(/＝/, "=", t); gsub(/≤/, "<=", t)
  gsub(/｛/, "{", t); gsub(/｝/, "}", t)
  t=tolower(t)
  gsub(/[+][/]?-/,"±",t)
  gsub(/\\?pi/, "π", t)
  gsub(/\^\{j0\}/,"^j0",t); gsub(/\^\{jπ\}/,"^jπ",t)
  gsub(/\^\{-1\}/,"^-1",t)
  return t
}
function need(ok,label) {
  if (!ok) miss=miss (miss=="" ? "" : "、") label
}
function check(s,a,    n,f) {
  miss=""
  n=split(a,f,";")
  if (s=="1a") {
    need(n==1 && f[1]=="y={3,5,-1,11,0,-2},0<=n<=5","卷积六项及下标范围")
  } else if (s=="1b") {
    need(n==2 && f[1]=="移位={4,-2,2,-1,3,0}","移位六项")
    need(f[2]=="反转={2,-2,4,0,3,-1}","反转六项")
  } else if (s=="2a") {
    need(n==3 && (f[1]=="x(e^j0)=2" || f[1]=="x(1)=2" || f[1]=="ω=0处=2"),"直流值")
    need(f[2]=="x(e^jπ)=4" || f[2]=="x(-1)=4" || f[2]=="ω=π处=4","交错和")
    need(f[3]=="∫=6π" || f[3]=="积分=6π","积分")
  } else if (s=="2b") {
    need(n==3 && f[1]=="能","实序列判断")
    need(f[2]=="x={3,1,-1}","原序列")
    need(f[3]=="x_ev={1,1,1}","偶部")
  } else if (s=="3a") {
    need(n==3 && f[1]=="折叠频率500hz","折叠频率")
    need(f[2] ~ /^折回[+]?150,-300,[+]?400hz$/,"折回频率的三项与符号")
    need(f[3]=="x[n]=3cos(0.3πn)-2sin(0.6πn)-4cos(0.8πn)" || f[3]=="x[n]=3cos(0.3πn)+2sin(-0.6πn)-4cos(0.8πn)","序列表达式")
  } else if (s=="3b") {
    need(n==4 && f[1]=="截止2560hz","理想截止上限与分栏")
    need(f[2]=="间隔10hz","512 点间隔")
    need(f[3]=="分辨率16hz","512 点分辨率")
    need(f[4]=="补零后间隔5hz,分辨率16hz","1024 点间隔与分辨率")
  } else if (s=="4a") {
    need(n==4 && (f[1]=="零点z=±1" || f[1]=="零点z=1,-1" || f[1]=="零点z=-1,1"),"零点")
    gsub(/j0[.]8/,"0.8j",f[2])
    need(f[2]=="极点z=±0.8j" || f[2]=="极点z=0.8j,-0.8j" || f[2]=="极点z=-0.8j,0.8j","极点")
    need(f[3] ~ /^h=0,(50\/9|5[.]56|5[.]556),0$/,"三点增益")
    need(f[4]=="带通","滤波器类型")
  } else if (s=="4b") {
    need(n==4 && (f[1]=="h(z)=(1-z^-1)/(1-0.6z^-1)" || f[1]=="h(z)=(z-1)/(z-0.6)"),"系统函数")
    need(f[2]=="零点z=1,极点z=0.6","零点与极点")
    gsub(/h\(1\)/,"h(e^j0)",f[3]); gsub(/h\(-1\)/,"h(e^jπ)",f[3])
    need(f[3]=="h(e^j0)=0,h(e^jπ)=1.25" || f[3]=="h(e^j0)=0,h(e^jπ)=5/4","两点增益")
    need(f[4]=="高通,iir,稳定","类型与稳定性")
  } else if (s=="5a") {
    need(n==1 && (f[1]=="x={6,6+2j,-2,6-2j}" || f[1]=="x={6,6+j2,-2,6-j2}"),"DFT 四项")
  } else if (s=="5b") {
    need(n==2 && f[1]=="y_c={-3,11,-2,14}","循环卷积四项")
    need(f[2]=="最少7点","通用最少点数")
  }
  if (miss!="") { printf "对不上 %s：请核对%s及书写格式\n",s,miss; errors++ }
}
/^[ \t]*#/ { current=""; next }
/^[ \t]*(过程|答案)[ \t]*[0-9][a-z][ \t]*(:|：)/ {
  isanswer=($0 ~ /^[ \t]*答案/)
  sub(/^[ \t]*(过程|答案)[ \t]*/, "")
  current=substr($0,1,2)
  sub(/^[0-9][a-z][ \t]*(:|：)[ \t]*/, "")
  if (!(current in valid)) { printf "未知题号 %s\n",current; errors++; next }
  if (isanswer) { answers[current]++; ans[current]=$0; next }
  steps[current]++
}
current!="" && norm($0)!="" {
  if (!isanswer) lines[current]++
  else { printf "答案 %s：请把结果只写在答案行\n",current; errors++ }
}
END {
  for (i=1; i<=total; i++) {
    s=ord[i]
    if (answers[s]!=1 || steps[s]!=1) {
      printf "标记 %s：过程 %d 次，答案 %d 次，各需一次\n",s,steps[s],answers[s]
      errors++; continue
    }
    printf "过程 %s 读到：%d 行非空\n",s,lines[s]
    if (!lines[s]) { printf "过程 %s：一行关键步都没有\n",s; errors++ }
    if (norm(ans[s])=="") { printf "答案 %s：这一格还空着\n",s; errors++; continue }
    printf "答案 %s 读到：%s\n",s,ans[s]
    check(s,norm(ans[s]))
  }
  if (!errors) print "十格：结果符合格式与数值，过程均非空"
  exit (errors ? 1 : 0)
}
' "$SHEET" || CODE=1
exit "$CODE"
