#!/bin/sh
# 从参考解生成变体，不读取、覆盖或复制个人作答。
set -eu
cd "$(dirname "$0")"
task="$PWD/0009-时域到DFT"
ref="$PWD/solutions/0009-时域到DFT/作答/作答.md"
work=$(mktemp -d)
trap 'rm -f "$work/作答.md" "$work/out"; rmdir "$work"' EXIT
sheet="$work/作答.md"
run_case() {
  code=0
  sh "$task/check.sh" "$task" "$work" > "$work/out" || code=$?
  if [ "$code" != "$1" ] || ! grep -Fq "$2" "$work/out"; then
    cat "$work/out"
    printf '预期退出码 %s，输出含 %s\n' "$1" "$2" >&2
    exit 1
  fi
}
cp "$ref" "$sheet"
run_case 0 '过程均非空'
sed '/^答案 /s/：.*/：/' "$ref" > "$sheet"
run_case 1 '答案 1a：这一格还空着'
[ "$(grep -c '这一格还空着' "$work/out")" = 10 ]
sed -e '/^答案 /s/；/;/g' -e '/^答案 /s/−/-/g' -e '/^答案 4a/s|±j0.8|+/-0.8j|' -e '/^答案 /s/π/pi/g' -e '/^答案 4b/s/H(e^{j0})/H(1)/' -e '/^答案 4b/s/1\.25/5\/4/' "$ref" > "$sheet"
run_case 0 '过程均非空'
sed '/^过程 1a：/,/^答案 1a：/{ /^过程 /!{ /^答案 /!d; }; }' "$ref" > "$sheet"
run_case 1 '过程 1a：一行关键步都没有'
sed '/^答案 5a：/p' "$ref" > "$sheet"
run_case 1 '标记 5a'
count=0
reject() {
  sed "/^答案 $1：/$2" "$ref" > "$sheet"
  run_case 1 "对不上 $1："
  count=$((count+1))
}
reject 1a 's/{3/{13/'
reject 1a 's/-2}/-20}/'
reject 1a 's/, 0≤n≤5//'
reject 1b 's/{4/{0,4/'
reject 1b 's/反转/移位/'
reject 2a 's/=2；/=20；/'
reject 2a 's/6π/16π/'
reject 2b 's/能/不能/'
reject 2b 's/{1,1,1}/{1,1,1,1}/'
reject 3a 's/500/1500/'
reject 3a 's/−300/−3000/'
reject 3a 's/150、//'
reject 3a 's/−2sin/+2sin/'
reject 3b 's/2560/12560/'
reject 3b 's/10 Hz/110 Hz/'
reject 3b 's/16 Hz/116 Hz/'
reject 3b 's/5 Hz、/15 Hz、/'
reject 3b 's/、分辨率 16 Hz//'
reject 3b 's/16 Hz$/8 Hz/'
reject 4a 's/±1/1/'
reject 4a 's/±j/j/'
reject 4a 's/H=0/H=10/'
reject 4a 's/带通/非带通/'
reject 4b 's/稳定/不稳定/'
reject 4b 's/稳定/稳定或不稳定/'
reject 4b 's/IIR/FIR/'
reject 4b 's/1\.25/1.256/'
reject 4b 's/0\.6/0.61/'
reject 4b 's/极点 z=0\.6/极点 z=0.65/'
reject 5a 's/{6/{16/'
reject 5a 's/2j}/2j,0}/'
reject 5b 's/14}/140}/'
reject 5b 's/7 点/17 点/'
reject 5b 's/7 点/7 点或 8 点/'
printf '已核对参考解、空答案、等价格式、过程留白、重复标记和 %d 组错误答案。\n' "$count"
