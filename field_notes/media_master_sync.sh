#!/usr/bin/env bash
set -uo pipefail

# Kender SMB (port 445) reachability check (rclone remote 'kender' uses type=smb)
export KENDER_HOST="${KENDER_HOST:-192.168.1.26}"
export KENDER_PORT="${KENDER_PORT:-445}"
if ! python3 -c "import socket,os; s=socket.create_connection((os.environ['KENDER_HOST'], int(os.environ['KENDER_PORT'])), 3); s.close()" 2>/dev/null; then
    echo 'INFO: Kender offline (expected overnight); skipping sync cleanly'
    exit 0
fi

# rclone sync commands from /etc/systemd/system/media-master-sync.service
/usr/bin/rclone sync kender:"Audio Books" "/media/jallred/jellyfin/Audio Books" --rc --rc-addr :5575 --stats 10s --track-renames --track-renames-strategy modtime --max-age 36h --min-age 15m --transfers 4 --bwlimit 20M --contimeout 30s --timeout 5m --retries 2
/usr/bin/rclone sync kender:music "/media/jallred/jellyfin/Music" --rc --rc-addr :5573 --stats 10s --track-renames --track-renames-strategy modtime --max-age 36h --min-age 15m --transfers 4 --bwlimit 20M --contimeout 30s --timeout 5m --retries 2
/usr/bin/rclone sync kender:Movies "/media/jallred/jellyfin/Movies" --rc --rc-addr :5572 --stats 10s --track-renames --track-renames-strategy modtime --max-age 36h --min-age 15m --transfers 1 --bwlimit 20M --contimeout 30s --timeout 5m --retries 2
/usr/bin/rclone sync kender:TV "/media/jallred/jellyfin/TV" --rc --rc-addr :5574 --stats 10s --track-renames --track-renames-strategy modtime --max-age 36h --min-age 15m --transfers 1 --bwlimit 20M --contimeout 30s --timeout 5m --retries 2
/usr/bin/rclone sync kender:Anime "/media/jallred/jellyfin/Anime" --rc --rc-addr :5576 --stats 10s --track-renames --track-renames-strategy modtime --max-age 36h --min-age 15m --transfers 1 --bwlimit 20M --contimeout 30s --timeout 5m --retries 2
