#!/usr/bin/env python3
"""context-usage.py — 讀塔台自己的 context 用量（`ctx-bridge/1` 檔），印一行 JSON（CT v6.6.0+）。

用法：
  python -X utf8 -I -B <control-tower>/scripts/context-usage.py --session <自己的 session id> [--threshold <0～95>]
         [--max-age 1800] [--dir <暫存目錄>]

規則的唯一權威：references/session-wrapup.md § context 用量來源（`ctx-bridge/1`）、§ context 門檻提醒。
  - 檔案：<暫存目錄>/claude-ctx-<session id>.json；暫存目錄預設 tempfile.gettempdir()（與 Node os.tmpdir() 相同）
  - 必填：session_id（必須等於 --session）、timestamp（epoch 秒）、used_percentage 或 remaining_percentage
  - 用量：有 used_percentage 用它，沒有就 100 - remaining_percentage；不用 used_pct
  - schema 存在但不是 ctx-bridge/1、過時（now - timestamp > max-age）、session 不符、檔案不存在、JSON 壞、數值超出 0～100 → 讀不到
輸出（一行 JSON）：
  {"available":bool,"used_percentage":n|null,"effective_window":n|null,"context_window_size":n|null,
   "age_s":n|null,"over":bool|null,"reason":"…"}
  over：available 且 --threshold 大於 0 時是 used_percentage >= threshold；其他情況 null。
exit 一律 0（讀不到也是 0，看 available 與 reason）。只讀：不寫任何檔、不讀別的 session 的檔、不讀環境變數。只用標準函式庫。
"""
import argparse
import json
import math
import os
import re
import sys
import tempfile
import time

SCHEMA = 'ctx-bridge/1'
UUID_RE = re.compile(r'^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$')
FUTURE_SLACK_S = 300  # timestamp 比現在晚超過這個秒數 → 當作讀不到（時鐘錯亂的檔永遠不會過時）
MAX_BYTES = 65536


def emit(available=False, reason='', used=None, eff=None, size=None, age=None, over=None):
    print(json.dumps({'available': available, 'used_percentage': used, 'effective_window': eff,
                      'context_window_size': size, 'age_s': age, 'over': over, 'reason': reason},
                     ensure_ascii=False, separators=(',', ':')))
    return 0


def is_num(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(v)


def tidy(v):
    """整數值輸出成整數（16.0 → 16），其他保留到小數第 1 位。"""
    return int(v) if float(v).is_integer() else round(float(v), 1)


def opt_int(v):
    """選填的視窗大小：正整數才採用，其他當作沒有。"""
    if is_num(v) and float(v).is_integer() and v > 0:
        return int(v)
    return None


class _Parser(argparse.ArgumentParser):
    def error(self, message):  # 參數錯也 exit 0，交給呼叫端看 reason
        raise ValueError(message)


def main(argv):
    p = _Parser(add_help=True, description='讀 ctx-bridge/1 檔，印一行 JSON（exit 一律 0）')
    p.add_argument('--session', required=True)
    p.add_argument('--max-age', type=int, default=1800)
    p.add_argument('--dir', default=None)
    p.add_argument('--threshold', type=int, default=None)
    try:
        a = p.parse_args(argv)
    except ValueError:
        return emit(reason='bad_args')
    if not UUID_RE.match(a.session or ''):
        return emit(reason='bad_session_arg')  # 只接受 UUID：檔名不會跑到別的路徑
    if a.max_age <= 0 or (a.threshold is not None and not 0 <= a.threshold <= 95):
        return emit(reason='bad_args')
    d = a.dir if a.dir else tempfile.gettempdir()
    path = os.path.join(d, 'claude-ctx-%s.json' % a.session)
    try:
        with open(path, 'rb') as fh:
            raw = fh.read(MAX_BYTES + 1)
    except FileNotFoundError:
        return emit(reason='no_file')
    except OSError:
        return emit(reason='read_error')
    if len(raw) > MAX_BYTES:
        return emit(reason='bad_json')
    try:
        data = json.loads(raw.decode('utf-8-sig'))
    except (UnicodeDecodeError, ValueError):
        return emit(reason='bad_json')
    if not isinstance(data, dict):
        return emit(reason='bad_json')
    if 'schema' in data and data['schema'] != SCHEMA:
        return emit(reason='schema_unknown')
    if data.get('session_id') != a.session:
        return emit(reason='session_mismatch')
    ts = data.get('timestamp')
    if not is_num(ts):
        return emit(reason='no_timestamp')
    now = time.time()
    age = int(now - ts)
    if age > a.max_age:
        return emit(reason='stale', age=age)
    if age < -FUTURE_SLACK_S:
        return emit(reason='future_timestamp', age=age)
    age = max(age, 0)
    if 'used_percentage' in data and data['used_percentage'] is not None:
        used = data['used_percentage']
        if not is_num(used):
            return emit(reason='bad_value', age=age)
    elif 'remaining_percentage' in data and data['remaining_percentage'] is not None:
        rem = data['remaining_percentage']
        if not is_num(rem):
            return emit(reason='bad_value', age=age)
        if not 0 <= rem <= 100:
            return emit(reason='out_of_range', age=age)
        used = 100 - rem
    else:
        return emit(reason='no_usage', age=age)  # 只有 used_pct 也算沒有：它另扣緩衝，不是同一個基準
    if not 0 <= used <= 100:
        return emit(reason='out_of_range', age=age)
    used = tidy(used)
    over = None
    if a.threshold is not None and a.threshold > 0:
        over = used >= a.threshold
    return emit(available=True, reason='ok', used=used, eff=opt_int(data.get('effective_window')),
                size=opt_int(data.get('context_window_size')), age=age, over=over)


if __name__ == '__main__':
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except (AttributeError, ValueError):
        pass
    try:
        main(sys.argv[1:])
    except Exception:  # noqa: BLE001 — 讀不到一律不報錯
        emit(reason='internal_error')
    sys.exit(0)
