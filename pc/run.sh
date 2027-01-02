#!/bin/bash
# run.sh : started by MICRO_BUILD.bat inside its own WSL Ubuntu. Installs what is missing, fetches the newest code, then makes every episode of pc/queue.txt. Safe to stop and start again.
H=$(pwd); B=ccr-1b6e8146-lxehy7; R=/home/user/Micro-build-; W=/opt/mb/work; L=/tmp/claude-0/s/869988156575
say(){ echo "[$(date +%H:%M)] $*"; }
exec 9>/var/lock/microbuild
if ! flock -n 9; then read -r -p "Masih berjalan. Ketik M lalu Enter untuk menghentikan yang lama dan mulai ulang: " q; [ "$q" = M -o "$q" = m ] || exit 1
 pkill -f "pc/one.sh"; pkill -f "microbuild_lane"; pkill -f "pipeline/v4"; kill $(cat /opt/mb/pid) 2>/dev/null; sleep 2; pkill -9 -f "pipeline/v4"; flock -w 20 9 || { echo "Tutup semua jendela Micro Build, jalankan: wsl --terminate MicroBuild"; exit 1; }; fi
mkdir -p /opt/mb; echo $$ > /opt/mb/pid
mkdir -p $W $L /home/user "$H/selesai" "$H/periksa" "$H/log"; [ -L $L/scratchpad ] || ln -sfn $W $L/scratchpad      # the code expects this path
if [ ! -f /opt/mb/apt4 ]; then say "Memasang program (sekali saja)..."
 export DEBIAN_FRONTEND=noninteractive; apt-get update -q >"$H/log/apt.log" 2>&1
 apt-get install -y -q git curl ca-certificates ffmpeg sox python3 xz-utils procps libx11-6 libxrender1 libxfixes3 libxi6 libxxf86vm1 libxkbcommon0 libsm6 libice6 libgl1 libegl1 libgomp1 >>"$H/log/apt.log" 2>&1 || { tail -5 "$H/log/apt.log"; say "GAGAL memasang program"; exit 1; }
 touch /opt/mb/apt4; fi
export PATH=/root/.local/bin:$PATH
if [ ! -d $R/.git ]; then say "Mengunduh kode..."; git clone -q --depth 1 -b $B https://github.com/ryofficeics-pixel/Micro-build-.git $R || exit 1; fi
pull(){ cd $R && git fetch -q --depth 1 origin $B && git reset -q --hard FETCH_HEAD; cp $R/pipeline/v4/run/*.sh $R/pipeline/v4/run/*.py $R/pc/clothq.txt $W/v4/ 2>/dev/null; chmod +x $W/v4/*.sh; }
# characters, clips, textures
if [ ! -f /opt/mb/kit1 ]; then K="$H/mb_kit.tar"; for q in 1 2; do [ -f "$K" -o -f "$K.0$q" ] || { for d in /mnt/?/Users/*/Downloads /mnt/?/Downloads; do [ -f "$d/mb_kit.tar.0$q" ] && { say "Mengambil mb_kit.tar.0$q dari folder Downloads"; cp "$d/mb_kit.tar.0$q" "$H/"; break; }; done; }; done
 [ -f "$K" ] || { [ -f "$K.01" -a -f "$K.02" ] && cat "$K.01" "$K.02" > "$K"; }
 [ -f "$K" ] || { say "mb_kit.tar.01 dan mb_kit.tar.02 belum ada. Unduh dari chat (boleh tetap di folder Downloads), lalu jalankan lagi."; exit 1; }
 say "Memeriksa dan membuka paket karakter..."; echo "89cae5c1caa24087b2ad469085d12aa137358116d991e2a07503a8dea8660e86  $K" | sha256sum -c --quiet || { rm -f "$K"; say "Paket belum lengkap: unduh ulang mb_kit.tar.01 dan .02 dari chat."; exit 1; }
 tar xf "$K" -C $W && touch /opt/mb/kit1 || { say "mb_kit.tar rusak: unduh ulang."; exit 1; }; fi
mkdir -p $W/v4/small $W/v4/ttest; pull || say "Tidak bisa mengambil kode terbaru, pakai yang ada."
if [ "$(cat /opt/mb/py 2>/dev/null)" != "$(md5sum < $R/pc/requirements.txt)" ]; then say "Memasang Blender dan pustaka Python (sekitar 1 GB, sekali saja)..."
 command -v uv >/dev/null || curl -LsSf https://astral.sh/uv/install.sh | sh >"$H/log/uv.log" 2>&1
 cd $R && uv venv -q --clear --python 3.13 .venv && uv pip install -q --python .venv/bin/python -r pc/requirements.txt || { say "GAGAL memasang pustaka Python"; exit 1; }
 md5sum < $R/pc/requirements.txt > /opt/mb/py; fi
if [ "$(cat /opt/mb/tts 2>/dev/null)" != "$(md5sum < $R/pc/requirements-tts.txt)" ]; then say "Memasang suara narator (sekitar 4 GB, sekali saja)..."
 cd $R && uv venv -q --clear --python 3.13 .venv-tts && uv pip install -q --python .venv-tts/bin/python -r pc/requirements-tts.txt || { say "GAGAL memasang suara"; exit 1; }
 md5sum < $R/pc/requirements-tts.txt > /opt/mb/tts; fi
export PATH=/opt/mb/node/bin:/root/.local/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin:/usr/lib/wsl/lib      # Linux programs only, not the Windows ones
if [ ! -f /opt/mb/node2 ]; then say "Memasang peramban untuk diagram..."
 ( set -e; U=https://nodejs.org/dist/latest-v22.x; F=$(curl -fsSL $U/SHASUMS256.txt | grep -oE "node-v[0-9.]+-linux-x64.tar.xz" | head -1); echo "$F"; rm -rf /opt/mb/node; mkdir -p /opt/mb/node; curl -fsSL $U/$F | tar xJ -C /opt/mb/node --strip-components=1
  node -v; npm install -g playwright@1.63.0; cd /opt/mb/node/lib/node_modules/playwright; for t in 1 2 3; do node cli.js install --with-deps chromium && exit 0; sleep 5; done; exit 1 ) >"$H/log/node.log" 2>&1 || { tail -8 "$H/log/node.log"; say "GAGAL memasang peramban (kirim file log/node.log)"; exit 1; }; touch /opt/mb/node2; fi
export NODE_PATH=$(npm root -g) LD_LIBRARY_PATH=/usr/lib/wsl/lib MB_GPU=CPU
cd $R; export MB_GPU=$(.venv/bin/python pipeline/v4/mbgpu.py 2>"$H/log/gpu.log" | tail -1); N=$(nproc); export TH=$((N/2>2?N/2:2)); M=$(free -g | awk 'NR==2{print $2}')
say "Perender: $MB_GPU $(nvidia-smi --query-gpu=name,memory.total --format=csv,noheader 2>/dev/null) | $N inti | $M GB memori"
[ "$MB_GPU" = CPU ] && { say "VGA belum terbaca. Update driver NVIDIA, jalankan 'wsl --update', restart PC. Detail: log/gpu.log"; [ "$MB_ANYWAY" ] || exit 1; }
[ "$1" = cek ] && exit 0
# clothes of the coming episodes are made while the graphics card renders
lane(){ local n V; while :; do for n in $(grep -oE "^[0-9]{3}" pc/queue.txt); do V=$(awk -v n=$n '$1==n{print $2}' pc/queue.txt); [ -f /opt/mb/done/$n.${V:-1} ] && continue; OUT="$H" FRESH=$V nice -n 5 bash pc/one.sh $n baju >> "$H/log/baju.log" 2>&1; done; sleep 600; done; }
export -f lane; export H; bash -c "lane # microbuild_lane" 9>&- & LANE=$!; trap 'kill $LANE 2>/dev/null; pkill -f "pipeline/v4"' EXIT; trap 'exit 1' INT TERM HUP
while :; do did=
 for n in $(grep -oE "^[0-9]{3}" pc/queue.txt); do V=$(awk -v n=$n '$1==n{print $2}' pc/queue.txt); D=/opt/mb/done/$n.${V:-1}; [ -f $D ] && continue
  [ "$(cat /opt/mb/fail/$n.${V:-1} 2>/dev/null || echo 0)" -ge 2 ] && continue
  say "Episode $n mulai"; t0=$SECONDS
  if OUT="$H" FRESH=$V bash pc/one.sh $n 2>&1 | tee -a "$H/log/ep$n.log"; [ ${PIPESTATUS[0]} = 0 ]; then mkdir -p /opt/mb/done; touch $D; say "Episode $n SELESAI ($(((SECONDS-t0)/60)) menit) -> selesai/MICRO_BUILD_EP$n.mp4"
  else mkdir -p /opt/mb/fail; echo $(($(cat /opt/mb/fail/$n.${V:-1} 2>/dev/null || echo 0)+1)) > /opt/mb/fail/$n.${V:-1}; say "Episode $n GAGAL, lihat log/ep$n.log"; fi
  did=1; pull; break; done
 [ "$did" ] && continue
 [ "$1" = sekali ] && exit 0
 say "Semua episode yang siap sudah selesai. Menunggu episode baru (cek tiap 15 menit)..."; sleep 900; pull; done
