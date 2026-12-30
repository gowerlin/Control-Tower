#!/usr/bin/env python3
"""check-frontmatter.py — CT 寫的 YAML frontmatter 寫入後自檢（T0549；v6.0.1 起隨 control-tower 發行；v6.1.0 起另檢查契約 v2 欄位，T0557；
v6.2.0 起另檢查 awaiting_user[].recommended 與 inbox_features，T0566；v6.3.0 起另檢查 awaiting_user[].multi 與多個代號的 recommended，T0573；
v6.4.0 起另檢查 menu_open，T0582；6.4.0 起另檢查重複鍵，T0585；6.5.2 起另檢查縮排比已有值的鍵深與可疑的鍵名，T0610；
v6.8.0 起另檢查頂層 id_prefix，T0646；6.8.0 起空清單只提示，T0648；v6.10.0 起另檢查工單的 deliverables，T0661；
v6.12.0 起另檢查工單的 API 額度欄位 credit／api_max_budget_usd／api_model／api_cost_usd，T0679）。

規則的權威是 control-tower/references/memory-protocol.md § YAML frontmatter 字串寫法與寫入後自檢。
本腳本只做其中「可機器檢查」的部分，規則有變以權威檔為準，再改這裡。

用法：
  python -X utf8 -I -B <control-tower>/scripts/check-frontmatter.py <路徑> [<路徑> ...]
  python -X utf8 -I -B <control-tower>/scripts/check-frontmatter.py _ct-workorders/            # 檢查目錄裡的 *.md（不含子目錄）
  python -X utf8 -I -B <control-tower>/scripts/check-frontmatter.py -r <目錄>                  # 含子目錄（略過 . 開頭的目錄）

  --recursive, -r  目錄連子目錄一起檢查
  --no-yaml        不用 PyYAML 做完整解析（只做本腳本的檢查；測試用）
  --verbose, -v    通過的檔也列出
  --quiet, -q      只印最後的結論一行

依賴：只用 Python 3.8+ 標準函式庫。環境裡有 PyYAML 時，本腳本自己的檢查都通過後，再用 yaml.safe_load
做一次完整解析（多抓本腳本沒涵蓋的語法錯誤）；沒有 PyYAML 一樣能用。

檢查項（問題代碼）：
  no-frontmatter        直接指定的檔第一行不是 ---（目錄掃描時沒有 frontmatter 的檔只略過、不算問題）
  bom                   檔案以 BOM 開頭（frontmatter 要從第一個位元組開始）
  unclosed-frontmatter  有開頭 --- 但找不到結尾 ---
  bad-escape            雙引號字串裡有 YAML 1.2 合法跳脫以外的 \\X（例：Windows 路徑的 \\U、\\m）
  unclosed-quote        引號字串沒有閉合
  stray-single-quote    單引號字串裡有單獨的 '（要寫成 ''）
  text-after-quote      雙引號字串結束後還有文字（字串裡有未跳脫的 "）
  unclosed-flow         [ ] 或 { } 沒有閉合
  plain-indicator       沒加引號的值以 YAML 指示字元開頭（` @ % * & ! , ] } 或 "- "、"? "）
  colon-in-plain        沒加引號的值裡有 ": "（或以 : 結尾）
  tab-indent            縮排用了 tab
  not-utf8              檔案不是 UTF-8
  duplicate-key         （6.4.0 起）同一層 mapping 出現兩次同一個鍵（任何 frontmatter；頂層、巢狀 map、清單項目、{ } 單行都算），
                        訊息寫出鍵名與兩處行號。PyYAML 對重複鍵不報錯、靜默取後者，BAT 的 js-yaml 則整份讀不到；
                        所以本腳本自己偵測，有沒有 PyYAML 都報（有 PyYAML 時另以自訂 loader 補抓）
  bad-indent            （6.5.2 起）縮排比上一個鍵（或清單項目）深，但上一個鍵已經有值：引號字串或 [ ] { } 之後任何更深的行，
                        或沒加引號的值之後更深的「鍵: 值」（多行純量的續行照舊可以）；任何 frontmatter 都檢查，有沒有 PyYAML 都報。
                        例：清單項目「  - id: ...」前面黏了別的字，變成頂層鍵，下一行就比它深。PyYAML 也會報錯，
                        但預設直譯器常常沒有 PyYAML；BAT 的 js-yaml 則整份讀不到
  plain-key-suspicious  （6.5.2 起）沒加引號的鍵名含連續空白或「 - 」（YAML 合法，但 CT 寫的鍵不會這樣寫；
                        多半是前面黏了別的字，讀者會讀到錯的鍵）；不印鍵名
  yaml-error            （有 PyYAML 時）完整解析失敗；只印 PyYAML 的問題描述，不印原文
  not-mapping           （有 PyYAML 時）frontmatter 頂層不是 mapping

契約 v2 欄位（v6.1.0 起；權威 memory-protocol.md § 契約 v2 欄位）。上面的語法檢查都通過後才做；
只對 schema_kind: tower-state 的檔檢查 v2 欄位（沒有這些欄位的 6.0.x 狀態檔照舊通過），waiting-user 與 deliverables 對任何檔都檢查：
  v2-type               bat_contract 不是整數（加了引號也算）；清單或清單項目的形狀不對（例：awaiting_user 不是清單）
  v2-missing            清單項目缺少必填鍵（awaiting_user：id、summary；user_actions：id、title；reminders：id、title、due_at）
  v2-id                 id 格式不符（awaiting_user ^U-\\d+$、user_actions ^A-\\d+$、reminders ^[a-z0-9-]{1,40}$）
  v2-option             options 的項目不是「<代號> <說明>」（代號 ^[A-Za-z0-9]{1,3}$），或同一筆的代號重複（不分大小寫）
  v2-length             summary／title 超過 120 字、command 超過 300 字
  v2-date               reminders 的 due_at（或 last_at）不是可解析的 ISO 日期或日期時間
  v2-next-id            next_ids.user 不是 "U-n"、next_ids.action 不是 "A-n"
  v2-recommended        （v6.2.0 起）awaiting_user 的 recommended 不是字串（沒加引號的數字也算）、對不到同一筆 options 的
                        任何代號（不分大小寫），或 options 是空清單（自由回答）卻寫了 recommended
                        （v6.3.0 起）recommended 有多個代號（以「、」連接）但該筆不是 multi: true，或其中任何一個代號對不到
  v2-features           （v6.2.0 起）inbox_features 不是字串清單（例：不是清單、項目是數字或巢狀清單）；不認得的值不報錯
  v2-multi              （v6.3.0 起）awaiting_user 的 multi 不是布林（只收不加引號的 true／false；加了引號、yes／no 都算錯）
  v2-menu-open          （v6.4.0 起）menu_open 不是物件；ids 不是 1～4 筆的清單、有一筆不是 "U-n"、重複或不在 awaiting_user 裡；
                        opened_at 不是帶冒號時區的日期時間（例 "2026-11-28T12:23:00+08:00"）。區塊與 { } 單行寫法都檢查
                        （v6.16.0 起 opened_at 的訊息附取時間的指令：bash date "+%Y-%m-%dT%H:%M:%S%:z"、
                        PowerShell Get-Date -Format "yyyy-MM-ddTHH:mm:ssK"；只改訊息，判斷不變）
  v2-id-prefix          （v6.8.0 起）頂層 id_prefix 不是字串，或不符合 ^[A-Z]{2,4}$（例：小寫 "xx"、5 個字母、沒加引號的 NO
                        會被 YAML 1.1 讀成布林、空值）；沒有前綴時不寫這個鍵
  v2-id-prefix-misplaced（v6.8.0 起）id_prefix 寫在 next_ids 底下；要寫在 frontmatter 頂層（與 inbox_features 同層），
                        讀者只讀頂層
  waiting-user          工單 frontmatter 的 waiting_user 不是 "U-n"
  deliverables          （v6.10.0 起；任何檔都檢查，權威 work-order-template.md § deliverables）不是 YAML block list、超過 20 筆、
                        項目不是 mapping 或非空字串、缺 path、path 不是 repo 相對路徑（以 / 開頭、磁碟代號、第一段以 ~ 開頭、
                        路徑段是 ..、反斜線、空字串、超過 500 字；只擋路徑段，a..b.md 可以）或在 _ct-workorders/ 之下（_ct-workorders/research/ 之下除外）、summary 超過 300 字、
                        categories 不是字串（清單）或某項超過 60 字、series 不符合 ^[a-z0-9][a-z0-9-]{0,79}$、version 超過 40 字、
                        不認得的鍵（含 category 別名）。訊息只寫行號與規則，不印值
  api-credit            （v6.12.0 起；任何檔都檢查，權威 work-order-template.md § credit 與 API 額度欄位）credit 不是 api／subscription
                        （含大小寫不符、拼錯）；api_max_budget_usd 不是不加引號的數字或不在 0.01～100；api_model 不是字串、不符合
                        ^[A-Za-z0-9][A-Za-z0-9._:-]*$ 或超過 128 字；api_cost_usd 不是不加引號、≥ 0 的數字。訊息只寫鍵名與規則，不印值
  v2-count（警告）      awaiting_user 超過 20 筆、user_actions 超過 20 筆或 reminders 超過 10 筆；只警告，不影響 exit code
  v2-multi-ignored（警告）（v6.3.0 起）options 少於 2 項（含空清單、沒有 options）卻寫了 multi: true；讀者會忽略它，
                        所以只警告，不影響 exit code
  v2-menu-open-ignored（警告）（v6.4.0 起）有 menu_open 但 inbox_features 沒有 "menu"；讀者不理會 menu_open，
                        所以只警告，不影響 exit code
  v2-id-prefix-ignored（警告）（v6.8.0 起）有頂層 id_prefix 但 inbox_features 沒有 "prefix"；讀者不理會 id_prefix，
                        所以只警告，不影響 exit code
  v2-empty-list（警告） （v6.8.0 起）awaiting_user、user_actions 或 reminders 寫成空清單 []；規則是沒有項目時不寫這個鍵。
                        讀者把 [] 當成沒有項目，所以只警告，不影響 exit code
  deliverables-empty-list（警告）（v6.10.0 起）deliverables 寫成空清單 [] 或空值；規則是沒有項目時不寫這個鍵。
                        讀者當成沒有項目，所以只警告，不影響 exit code（與狀態檔的 v2-empty-list 是不同代碼）
  v2-skipped（警告）    本腳本的小型解析器看不懂這份 frontmatter，契約 v2 欄位（或 6.4.0 起的重複鍵）沒有檢查（語法檢查照常）；
                        6.5.2 起看不懂的縮排也發這個警告並寫出行號（6.5.1 以前靜默跳過）

輸出：只印檔名、行號、欄號與問題類型，不印檔案原文。問題印成「- FAIL …」，警告印成「- WARN …」（格式相同）。
exit 0 = 全部通過（可以有警告）；1 = 有問題；2 = 用法錯誤或路徑不存在。

所有輸入只讀，不寫任何檔。
"""
import argparse
import os
import re
import sys

BS = chr(92)  # 反斜線；原始碼裡不直接寫反斜線字面，避免編輯工具改寫
# YAML 1.2 雙引號字串的合法跳脫（反斜線後一個字元）；x／u／U 另外要求 2／4／8 個十六進位數字
SIMPLE_ESCAPES = set('0abtnvfre "/N_LP' + '\t' + BS)
HEX_ESCAPES = {'x': 2, 'u': 4, 'U': 8}
HEXDIGITS = set('0123456789abcdefABCDEF')
PLAIN_BAD_FIRST = {
    '`': '以 ` 開頭（YAML 保留字元）',
    '@': '以 @ 開頭（YAML 保留字元）',
    '%': '以 % 開頭（YAML 指示字元）',
    '*': '以 * 開頭（會被當成別名）',
    '&': '以 & 開頭（會被當成錨點）',
    '!': '以 ! 開頭（會被當成標籤）',
    ',': '以 , 開頭（YAML 指示字元）',
    ']': '以 ] 開頭（YAML 指示字元）',
    '}': '以 } 開頭（YAML 指示字元）',
}
BLOCK_SCALAR_RE = re.compile(r'^[|>][0-9+-]*[ \t]*(#.*)?$')
PROBLEM_TEXT = {
    'no-frontmatter': '第一行不是 ---（沒有 frontmatter）',
    'bom': '檔案以 BOM 開頭；frontmatter 要從第一個位元組開始',
    'unclosed-frontmatter': '有開頭 --- 但找不到結尾 ---',
    'unclosed-quote': '引號字串沒有閉合',
    'stray-single-quote': "單引號字串裡有單獨的 '（字串內的 ' 要寫成 ''）",
    'text-after-quote': '雙引號字串結束後還有文字（字串內有未跳脫的 "）；含反斜線或雙引號的值改用單引號',
    'unclosed-flow': '[ ] 或 { } 沒有閉合',
    'colon-in-plain': '沒加引號的值裡有「: 」或以 : 結尾；整個值要加引號',
    'tab-indent': '縮排用了 tab；YAML 縮排只能用空白',
    'not-utf8': '檔案不是 UTF-8',
    'not-mapping': 'frontmatter 頂層不是 mapping（鍵: 值）',
    'plain-key-suspicious': '沒加引號的鍵名含連續空白或「 - 」，多半是前面黏了別的字（例：清單項目的「- 」前少了換行）；檢查這一行',
}
# 6.5.2+：縮排比上一個鍵深，但上一個鍵已經有值（例：一行前面黏了別的字，把清單項目變成頂層鍵）
BAD_INDENT_MSG = ('第 %d 行縮排比上一個鍵深，但上一個鍵已經有值（第 %d 行，%s）；'
                  '這一行要和上一個鍵對齊，或上一個鍵的值改成換行後縮排的子項目（BAT 的 YAML 解析會整份讀不到）')


class FileReport:
    def __init__(self, path):
        self.path = path
        self.items = []  # (line, col, code, message)；line／col 從 1 起算，0 表示不適用
        self.warnings = []  # 同上格式；只警告，不影響 exit code（v6.1.0+）

    def add(self, line, col, code, msg=None):
        self.items.append((line, col, code, msg or PROBLEM_TEXT.get(code, code)))

    def warn(self, line, col, code, msg):
        self.warnings.append((line, col, code, msg))


# ---------------------------------------------------------------- 掃描器

class Scanner:
    """逐字掃描 frontmatter 的行（不含開頭與結尾的 ---）。line_base = 第一行在檔案中的行號。"""

    def __init__(self, lines, line_base, rep):
        self.lines = lines
        self.base = line_base
        self.rep = rep

    def report(self, i, j, code, msg=None):
        self.rep.add(self.base + i, j + 1, code, msg)

    # 雙引號字串：(i, j) 指在開頭的 "；回傳 (i2, j2, ok)，(i2, j2) 指在結尾 " 之後
    def scan_double(self, i, j):
        start = (i, j)
        line = self.lines[i]
        k = j + 1
        bad = []
        while True:
            if k >= len(line):
                i += 1
                if i >= len(self.lines):
                    return start, None, bad
                line = self.lines[i]
                k = 0
                continue
            c = line[k]
            if c == '"':
                return start, (i, k + 1), bad
            if c == BS:
                if k + 1 >= len(line):  # 行尾的反斜線 = 跳脫換行（合法）
                    k += 1
                    continue
                e = line[k + 1]
                if e in HEX_ESCAPES:
                    n = HEX_ESCAPES[e]
                    digits = line[k + 2:k + 2 + n]
                    if len(digits) != n or not all(d in HEXDIGITS for d in digits):
                        bad.append((i, k, '雙引號內的 ' + BS + e + ' 後面要接 %d 個十六進位數字（Windows 路徑請改用單引號或正斜線）' % n))
                        k += 2
                        continue
                    k += 2 + n
                    continue
                if e not in SIMPLE_ESCAPES:
                    shown = BS + e if ' ' < e < chr(127) else '反斜線＋U+%04X' % ord(e)  # 非 ASCII 只印碼位
                    bad.append((i, k, '雙引號內的 ' + shown + ' 不是合法跳脫（含反斜線的值改用單引號或正斜線）'))
                k += 2
                continue
            k += 1

    # 單引號字串：'' 是一個 '；單獨的 ' 結束字串
    def scan_single(self, i, j):
        start = (i, j)
        line = self.lines[i]
        k = j + 1
        while True:
            if k >= len(line):
                i += 1
                if i >= len(self.lines):
                    return start, None
                line = self.lines[i]
                k = 0
                continue
            if line[k] == "'":
                if k + 1 < len(line) and line[k + 1] == "'":
                    k += 2
                    continue
                return start, (i, k + 1)
            k += 1

    def rest_is_empty(self, i, j):
        rest = self.lines[i][j:]
        s = rest.lstrip(' \t')
        return s == '' or (s.startswith('#') and (len(rest) > len(s) or j == 0))

    def quoted(self, i, j, as_key_allowed):
        """掃描 (i, j) 開始的引號字串。回傳 (下一個要看的行號, 是否為鍵, 鍵之後的欄)。"""
        q = self.lines[i][j]
        if q == '"':
            start, end, bad = self.scan_double(i, j)
        else:
            start, end = self.scan_single(i, j)
            bad = []
        for (bi, bj, msg) in bad:
            self.report(bi, bj, 'bad-escape', msg)
        if end is None:
            self.report(start[0], start[1], 'unclosed-quote')
            return start[0] + 1, False, None
        ei, ej = end
        rest = self.lines[ei][ej:]
        stripped = rest.lstrip(' \t')
        if as_key_allowed and ei == start[0] and stripped.startswith(':') and (len(stripped) == 1 or stripped[1] in ' \t'):
            return ei, True, ej + (len(rest) - len(stripped)) + 1
        if self.rest_is_empty(ei, ej):
            return ei + 1, False, None
        if ei != start[0]:
            # 跨行後才閉合又接著文字：多半是開頭那行少了結尾引號
            self.report(start[0], start[1], 'unclosed-quote')
            return start[0] + 1, False, None
        if q == "'":
            self.report(ei, ej - 1, 'stray-single-quote')
        else:
            self.report(ei, ej - 1, 'text-after-quote')
        return ei + 1, False, None

    def flow(self, i, j):
        """[ ] 或 { }：檢查裡面的引號字串與括號閉合。回傳下一個要看的行號。"""
        start = (i, j)
        depth = 0
        k = j
        while True:
            if i >= len(self.lines):
                self.report(start[0], start[1], 'unclosed-flow')
                return start[0] + 1
            line = self.lines[i]
            if k >= len(line):
                i += 1
                k = 0
                continue
            c = line[k]
            if c in '[{':
                depth += 1
            elif c in ']}':
                depth -= 1
                if depth == 0:
                    if self.rest_is_empty(i, k + 1):
                        return i + 1
                    self.report(i, k + 1, 'unclosed-flow', '[ ] 或 { } 結束後還有文字')
                    return i + 1
            elif c == '"':
                _, end, bad = self.scan_double(i, k)
                for (bi, bj, msg) in bad:
                    self.report(bi, bj, 'bad-escape', msg)
                if end is None:
                    self.report(i, k, 'unclosed-quote')
                    return start[0] + 1
                i, k = end
                continue
            elif c == "'":
                _, end = self.scan_single(i, k)
                if end is None:
                    self.report(i, k, 'unclosed-quote')
                    return start[0] + 1
                i, k = end
                continue
            elif c == '#' and (k == 0 or line[k - 1] in ' \t'):
                i += 1
                k = 0
                continue
            k += 1

    def value(self, i, j, parent_indent):
        """檢查從 (i, j) 開始的值。回傳 (下一個要看的行號, 區塊字串的父縮排或 None)。
        6.5.2+：另把值的種類記在 self.vkind（'empty'／'closed'＝引號字串或 [ ] { }／'plain'／'block'），給 bad-indent 用。"""
        line = self.lines[i]
        v = line[j:]
        if v.strip() == '' or v.lstrip().startswith('#'):
            self.vkind = 'empty'
            return i + 1, None
        c = v[0]
        if c in '"\'':
            ni, is_key, kj = self.quoted(i, j, as_key_allowed=False)
            self.vkind = 'closed'
            return ni, None
        if c in '[{':
            self.vkind = 'closed'
            return self.flow(i, j), None
        if c in '|>' and BLOCK_SCALAR_RE.match(v):
            self.vkind = 'block'
            return i + 1, parent_indent
        self.plain(i, j)
        self.vkind = 'plain'
        return i + 1, None

    def plain(self, i, j):
        v = self.lines[i][j:]
        m = re.search(r'[ \t]#', v)
        body = v[:m.start()] if m else v
        body = body.rstrip(' \t')
        if not body:
            return
        c = body[0]
        if c in PLAIN_BAD_FIRST:
            self.report(i, j, 'plain-indicator', '沒加引號的值' + PLAIN_BAD_FIRST[c] + '；整個值要加引號')
            return
        if c in '-?' and (len(body) == 1 or body[1] in ' \t'):
            self.report(i, j, 'plain-indicator', '沒加引號的值以「' + c + ' 」開頭；整個值要加引號')
            return
        for k in range(len(body)):
            if body[k] == ':' and (k + 1 == len(body) or body[k + 1] in ' \t'):
                self.report(i, j + k, 'colon-in-plain')
                return

    def bad_indent(self, i, col, prev):
        """6.5.2+：第 i 行縮排比上一個鍵（或清單項目）深，但上一個鍵已經有值。prev = (上一個鍵的行, 欄, 種類)。"""
        what = '值是引號字串或 [ ] { }' if prev[2] == 'closed' else '值沒加引號，續行不能是「鍵: 值」'
        self.report(i, col, 'bad-indent', BAD_INDENT_MSG % (self.base + i, self.base + prev[0], what))

    def run(self):
        block_indent = None
        # 6.5.2+（bad-indent）：上一個「鍵: 值」或清單項目的 (行, 鍵或 - 的欄, 值的種類)；
        # 種類 'closed'（引號字串、[ ] { }）之後不能有更深的行；'plain' 之後更深的行只能是多行純量的續行（不能是「鍵: 值」）
        prev = None
        i = 0
        n = len(self.lines)
        while i < n:
            line = self.lines[i]
            if block_indent is not None:
                ind = len(line) - len(line.lstrip(' '))
                if line.strip() == '' or ind > block_indent:
                    i += 1
                    continue
                block_indent = None
            stripped = line.lstrip(' \t')
            if stripped == '' or stripped.startswith('#'):
                i += 1
                continue
            lead = line[:len(line) - len(stripped)]
            if '\t' in lead:
                self.report(i, lead.index('\t'), 'tab-indent')
            j = len(lead)
            # cont：上一個值是沒加引號的純量，這一行更深 → 多行純量的續行（照 6.5.1 以前的檢查，不改 prev）；
            # 續行若是「鍵: 值」就是 bad-indent（YAML 不允許）
            cont = prev is not None and j > prev[1]
            if cont and prev[2] == 'closed':
                self.bad_indent(i, j, prev)
                prev = None  # 同一段只報一次
                cont = False
            # 清單項目「- 」（可連續）
            is_item = False
            dash_col = j
            while j < len(line) and line[j] == '-' and (j + 1 == len(line) or line[j + 1] in ' \t'):
                is_item = True
                dash_col = j
                j += 1
                while j < len(line) and line[j] in ' \t':
                    j += 1
            if j >= len(line):
                if not cont:
                    prev = None  # 「- 」之後換行：子節點在下面
                i += 1
                continue
            key_col = j
            c = line[j]
            if c in '"\'':
                ni, is_key, kj = self.quoted(i, j, as_key_allowed=True)
                if not is_key:
                    if not cont:
                        prev = (i, dash_col, 'closed')
                    i = ni
                    continue
                if cont:
                    self.bad_indent(i, len(lead), prev)
                while kj < len(line) and line[kj] in ' \t':
                    kj += 1
                key_line = i
                i, block_indent = self.value(i, kj, key_col)
                prev = None if self.vkind in ('empty', 'block') else (key_line, key_col, self.vkind)
                continue
            if c in '[{':
                if not cont:
                    prev = (i, dash_col, 'closed')
                i = self.flow(i, j)
                continue
            if c == '?' and (j + 1 == len(line) or line[j + 1] in ' \t'):
                if not cont:
                    prev = None
                i += 1
                continue
            # 找鍵的「:」：第一個後面接空白或在行尾的 :（在註解之前）
            m = re.search(r'[ \t]#', line[j:])
            seg_end = j + m.start() if m else len(line)
            colon = None
            for k in range(j, seg_end):
                if line[k] == ':' and (k + 1 == len(line) or line[k + 1] in ' \t'):
                    colon = k
                    break
            if colon is not None and line[j] not in PLAIN_BAD_FIRST:
                if cont:
                    self.bad_indent(i, len(lead), prev)
                key_text = line[j:colon].rstrip(' \t')
                if '  ' in key_text or ' - ' in key_text:  # 6.5.2+：鍵名不印出來（輸出不印原文）
                    self.report(i, j, 'plain-key-suspicious')
                vj = colon + 1
                while vj < len(line) and line[vj] in ' \t':
                    vj += 1
                key_line = i
                i, block_indent = self.value(i, vj, key_col)
                prev = None if self.vkind in ('empty', 'block') else (key_line, key_col, self.vkind)
                continue
            if is_item:
                if c in '|>' and BLOCK_SCALAR_RE.match(line[j:]):
                    block_indent = key_col - 2 if key_col >= 2 else 0
                    if not cont:
                        prev = None
                    i += 1
                    continue
                self.plain(i, j)
                if not cont:
                    prev = (i, dash_col, 'plain')
            # 不是鍵也不是清單項目：多行純量的續行，不檢查
            i += 1


# ---------------------------------------------------------------- 契約 v2 欄位（v6.1.0+）
#
# 權威：memory-protocol.md § 契約 v2 欄位。只在上面的語法檢查全部通過後才跑，所以這裡的小型解析器
# 只需要看懂 CT 會寫的 YAML 子集（區塊 mapping／清單、引號字串、單層 [ ] 清單）；看不懂的寫法跳過不判斷。

V2_LISTS = ('awaiting_user', 'user_actions', 'reminders')
V2_LIMITS = {'awaiting_user': 20, 'user_actions': 20, 'reminders': 10}
V2_ID_RE = {
    'awaiting_user': (re.compile(r'^U-[0-9]+$'), 'U-<數字>'),
    'user_actions': (re.compile(r'^A-[0-9]+$'), 'A-<數字>'),
    'reminders': (re.compile(r'^[a-z0-9-]{1,40}$'), '1～40 個小寫英數字或 -'),
}
V2_REQUIRED = {
    'awaiting_user': ('id', 'summary'),
    'user_actions': ('id', 'title'),
    'reminders': ('id', 'title', 'due_at'),
}
V2_LEN_LIMITS = {'summary': 120, 'title': 120, 'command': 300}
V2_OPTION_RE = re.compile(r'^([A-Za-z0-9]{1,3})[ \t]+[^ \t]')
V2_INT_RE = re.compile(r'^[-+]?[0-9]+$')
# 沒加引號時 YAML 不會讀成字串的純量（數字、布林、null；v6.2.0+ 的 recommended／inbox_features 用來判斷型別）
V2_NON_STR_PLAIN_RE = re.compile(r'^(?:[-+]?(?:[0-9][0-9_]*(?:\.[0-9_]*)?|\.[0-9]+)(?:[eE][-+]?[0-9]+)?'
                                 r'|0[xX][0-9a-fA-F_]+|0[oO][0-7_]+|[-+]?\.(?:inf|Inf|INF)|\.(?:nan|NaN|NAN)'
                                 r'|true|True|TRUE|false|False|FALSE|yes|Yes|YES|no|No|NO|on|On|ON|off|Off|OFF'
                                 r'|null|Null|NULL|~)$')
# v6.3.0+：awaiting_user[].multi 只接受 YAML 1.2 core 的布林（yes／no／on／off 在 YAML 1.2 是字串，不收）
V2_BOOL_RE = re.compile(r'^(?:true|True|TRUE|false|False|FALSE)$')
IDEO_COMMA = chr(0x3001)  # 「、」；v6.3.0+ 多個推薦代號的分隔
MENU_IDS_MAX = 4  # v6.4.0+：menu_open.ids 1～4 筆（原生選單一次最多 4 題）
MENU_TZ_RE = re.compile(r'[+-][0-9]{2}:[0-9]{2}$')  # v6.4.0+：menu_open.opened_at 的時區要帶冒號（+08:00）
# v6.16.0+：只是訊息文字（判斷不變）——附上取時間的指令；%z 產生的 +0800 不符合
MENU_TIME_HINT = ('；取值用 bash date "+%Y-%m-%dT%H:%M:%S%:z" 或 PowerShell Get-Date -Format "yyyy-MM-ddTHH:mm:ssK"'
                  '（%z 會產生沒有冒號的 +0800，不符合）')
ID_PREFIX_RE = re.compile(r'^[A-Z]{2,4}$')  # v6.8.0+：頂層 id_prefix（與工單前綴同一條規則）
# v6.10.0+：工單 deliverables（權威 work-order-template.md § deliverables）
DELIV_MAX = 20
DELIV_KEYS = ('path', 'summary', 'categories', 'series', 'version')
DELIV_LEN = {'path': 500, 'summary': 300, 'version': 40, 'category': 60}  # category = categories 的每一項
SERIES_RE = re.compile(r'^[a-z0-9][a-z0-9-]{0,79}$')
DRIVE_RE = re.compile(r'^[A-Za-z]:')
CT_DIR = '_ct-workorders'
CT_RESEARCH_DIR = '_ct-workorders/research'
# v6.12.0+：工單的 API 額度欄位（權威 work-order-template.md § credit 與 API 額度欄位）
API_CREDIT_VALUES = ('api', 'subscription')
API_NUMBER_RE = re.compile(r'^[0-9]+(?:\.[0-9]+)?$')  # 不加引號的十進位數字（不收正負號、指數、.inf／.nan）
API_BUDGET_MIN, API_BUDGET_MAX = 0.01, 100.0
API_MODEL_RE = re.compile(r'^[A-Za-z0-9][A-Za-z0-9._:-]*$')  # 同 BAT 的模型 id 規則
API_MODEL_MAX = 128
V2_DATE_RE = re.compile(r'^([0-9]{4})-([0-9]{2})-([0-9]{2})'
                        r'(?:[Tt ]([0-9]{2}):([0-9]{2})(?::([0-9]{2})(?:[.,][0-9]+)?)?'
                        r'(?:[Zz]|[+-]([0-9]{2})(?::?([0-9]{2}))?)?)?$')
KEY_RE = re.compile(r'^([A-Za-z0-9_][A-Za-z0-9_. -]*?)[ \t]*:(?:[ \t]+|$)')


class Node:
    """kind：'map'（value = {鍵: (節點, 鍵的行, 鍵的欄)}）／'seq'（value = [節點]）／'scalar'。
    scalar 的 style：'plain'／'double'／'single'／'block'／'other'（看不懂的寫法，value 為 None）。line／col 從 0 起算。"""
    __slots__ = ('kind', 'value', 'style', 'line', 'col', 'raw')

    def __init__(self, kind, value, line, col, style=None, raw=None):
        self.kind = kind
        self.value = value
        self.style = style
        self.line = line
        self.col = col
        self.raw = raw  # v6.4.0+：{ } 單行 mapping 的原文（只給 menu_open 的檢查用；其他鍵照舊當成看不懂的寫法）


def _indent(s):
    return len(s) - len(s.lstrip(' '))


def _meaningful(s):
    t = s.strip()
    return t != '' and not t.startswith('#')


def _is_item(content):
    return content[:1] == '-' and (len(content) == 1 or content[1] in ' \t')


def _quote_end(text, k):
    """text[k] 是引號；回傳結尾引號之後的位置，沒閉合回傳 None。"""
    q = text[k]
    m = k + 1
    while m < len(text):
        c = text[m]
        if q == '"' and c == BS:
            m += 2
            continue
        if c == q:
            if q == "'" and m + 1 < len(text) and text[m + 1] == "'":
                m += 2
                continue
            return m + 1
        m += 1
    return None


def _decode_double(body):
    out = []
    k = 0
    while k < len(body):
        c = body[k]
        if c == BS and k + 1 < len(body):
            e = body[k + 1]
            if e in HEX_ESCAPES:
                n = HEX_ESCAPES[e]
                try:
                    out.append(chr(int(body[k + 2:k + 2 + n], 16)))
                    k += 2 + n
                    continue
                except ValueError:
                    pass
            out.append({'n': chr(10), 't': chr(9), '0': chr(0)}.get(e, e))
            k += 2
            continue
        out.append(c)
        k += 1
    return ''.join(out)


def _scalar(text, line, col):
    t = text.strip()
    if t[:1] in ('"', "'"):
        end = _quote_end(t, 0)
        if end is None:
            return Node('scalar', None, line, col, 'other')
        body = t[1:end - 1]
        if t[0] == '"':
            return Node('scalar', _decode_double(body), line, col, 'double')
        return Node('scalar', body.replace("''", "'"), line, col, 'single')
    m = re.search(r'[ \t]#', t)
    if m:
        t = t[:m.start()]
    t = t.strip()
    return Node('scalar', t if t else None, line, col, 'plain')


def _split_flow(text):
    """text 以 [ 或 { 開頭；回傳 (頂層項目的原文清單, 結尾之後的文字)，沒閉合回傳 None。"""
    items, cur, k, depth = [], [], 1, 1
    while k < len(text):
        c = text[k]
        if c in ('"', "'"):
            end = _quote_end(text, k)
            if end is None:
                return None
            cur.append(text[k:end])
            k = end
            continue
        if c in '[{':
            depth += 1
        elif c in ']}':
            depth -= 1
            if depth == 0:
                items.append(''.join(cur))
                return [x.strip() for x in items if x.strip()], text[k + 1:]
        elif c == ',' and depth == 1:
            items.append(''.join(cur))
            cur = []
            k += 1
            continue
        cur.append(c)
        k += 1
    return None


class MiniYaml:
    def __init__(self, lines):
        self.lines = list(lines)
        self.n = len(self.lines)
        self.dups = []  # 6.4.0+：同一層 mapping 的重複鍵 (鍵, 第一次的行, 欄, 重複的行, 欄)；行欄從 0 起算
        # 6.5.2+：看不懂的縮排 (種類, 行, 欄, 上一個鍵或項目的行)；種類 'bad-indent'（上一個已經有值，或沒有上一個）／
        # 'skipped'（其他看不懂的縮排）。6.5.1 以前這裡靜默跳過；行欄從 0 起算
        self.indent_issues = []

    def walk_flow_maps(self, node, out):
        """6.4.0+：找出 { } 單行 mapping 裡的重複鍵（只看單行寫法的頂層；行號都是那一行）。"""
        if node is None:
            return
        if node.kind == 'map':
            for sub, _, _ in node.value.values():
                self.walk_flow_maps(sub, out)
        elif node.kind == 'seq':
            for sub in node.value:
                self.walk_flow_maps(sub, out)
        elif node.style == 'other' and node.raw is not None and node.raw.startswith('{'):
            got = _split_flow(node.raw)
            if got is None:
                return
            seen = set()
            for item in got[0]:
                m = KEY_RE.match(item + ' ')
                if not m:
                    continue
                key = m.group(1).strip()
                if key in seen:
                    out.append((key, node.line, node.col, node.line, node.col))
                seen.add(key)

    def next_meaningful(self, i):
        while i < self.n and not _meaningful(self.lines[i]):
            i += 1
        return i

    def parse_node(self, i, min_indent):
        i = self.next_meaningful(i)
        if i >= self.n:
            return None, i
        ind = _indent(self.lines[i])
        if ind < min_indent:
            return None, i
        if _is_item(self.lines[i][ind:]):
            return self.parse_seq(i, ind)
        return self.parse_map(i, ind)

    def _indent_issue(self, i, li, prev_line, prev_has_value):
        """6.5.2+：記下看不懂的縮排（不再靜默跳過）。上一個鍵或項目已經有值、或沒有上一個 → bad-indent，其他 → skipped。"""
        kind = 'bad-indent' if prev_line is None or prev_has_value else 'skipped'
        self.indent_issues.append((kind, i, li, prev_line))

    def parse_map(self, i, ind):
        node = Node('map', {}, i, ind)
        prev_line, prev_has_value = None, False  # 6.5.2+：上一個鍵的行、是否有行內值
        while True:
            i = self.next_meaningful(i)
            if i >= self.n:
                break
            line = self.lines[i]
            li = _indent(line)
            if li < ind:
                break
            if li > ind:
                self._indent_issue(i, li, prev_line, prev_has_value)  # 6.5.1 以前：靜默跳過
                i += 1
                continue
            content = line[ind:]
            if _is_item(content):
                break
            m = KEY_RE.match(content)
            if not m:
                prev_line, prev_has_value = i, False  # 6.5.2+：看不懂的鍵（例：加了引號的鍵），它底下的行只發 v2-skipped
                i += 1
                continue
            key = m.group(1).strip()
            key_line = i
            vj = ind + m.end()
            prev_line, prev_has_value = key_line, _meaningful(line[vj:])
            if not _meaningful(line[vj:]):
                j = self.next_meaningful(i + 1)
                if j < self.n and _indent(self.lines[j]) == ind and _is_item(self.lines[j][ind:]):
                    val, i = self.parse_seq(j, ind)
                elif j < self.n and _indent(self.lines[j]) > ind:
                    val, i = self.parse_node(j, ind + 1)
                else:
                    val, i = Node('scalar', None, i, vj, 'plain'), i + 1
            else:
                val, i = self.inline(i, vj, ind)
            if key in node.value:  # 6.4.0+：重複鍵（YAML 1.2 不允許；BAT 的 js-yaml 會整份讀不到）
                _, pl, pc = node.value[key]
                self.dups.append((key, pl, pc, key_line, ind))
            node.value[key] = (val, key_line, ind)
        return node, i

    def parse_seq(self, i, ind):
        node = Node('seq', [], i, ind)
        prev_line, prev_has_value = None, False  # 6.5.2+：上一個項目的行、是否是行內的值（純量、[ ] { }）
        while True:
            i = self.next_meaningful(i)
            if i >= self.n:
                break
            line = self.lines[i]
            li = _indent(line)
            if li != ind or not _is_item(line[ind:]):
                if li > ind:
                    self._indent_issue(i, li, prev_line, prev_has_value)  # 6.5.1 以前：靜默跳過
                    i += 1
                    continue
                break
            k = ind + 1
            while k < len(line) and line[k] in ' \t':
                k += 1
            rest = line[k:]
            item_line = i
            prev_line = item_line
            prev_has_value = _meaningful(rest) and not (rest[:1] not in ('"', "'", '[', '{') and KEY_RE.match(rest)) \
                and not _is_item(rest)
            if not _meaningful(rest):
                val, i = self.parse_node(i + 1, ind + 1)
                if val is None:
                    val = Node('scalar', None, item_line, k, 'plain')
            elif rest[:1] not in ('"', "'", '[', '{') and KEY_RE.match(rest):
                self.lines[i] = ' ' * k + rest  # 「- 鍵: 值」：把「- 」當成縮排，往下當 mapping 讀
                val, i = self.parse_map(i, k)
            elif _is_item(rest):
                self.lines[i] = ' ' * k + rest
                val, i = self.parse_seq(i, k)
            else:
                val, i = self.inline(i, k, ind)
            val.line, val.col = item_line, k
            node.value.append(val)
        return node, i

    def _join_until(self, i, t, done):
        """從第 i 行的 t 開始，必要時接下一行，直到 done(text) 不是 None。回傳 (text, 最後一行)。"""
        text, j = t, i
        while done(text) is None and j + 1 < self.n:
            j += 1
            text += ' ' + self.lines[j].strip()
        return text, j

    def inline(self, i, vj, ind):
        line = self.lines[i]
        t = line[vj:].lstrip(' \t')
        col = len(line) - len(t)
        if t[:1] in '|>' and BLOCK_SCALAR_RE.match(t):
            j = i + 1
            while j < self.n and (not self.lines[j].strip() or _indent(self.lines[j]) > ind):
                j += 1
            text = ' '.join(self.lines[x].strip() for x in range(i + 1, j))
            return Node('scalar', text, i, col, 'block'), j
        if t[:1] in '[{':
            text, j = self._join_until(i, t, _split_flow)
            got = _split_flow(text)
            if got is None or t[0] == '{':
                return Node('scalar', None, i, col, 'other', raw=text if got is not None else None), j + 1
            return Node('seq', [_scalar(x, i, col) for x in got[0]], i, col), j + 1
        if t[:1] in ('"', "'"):
            text, j = self._join_until(i, t, lambda s: _quote_end(s, 0))
            return _scalar(text, i, col), j + 1
        j = i + 1
        while j < self.n and self.lines[j].strip() and _indent(self.lines[j]) > ind:
            j += 1  # 多行純量的續行
        return _scalar(t, i, col), j


def _str_value(node):
    if node is None or node.kind != 'scalar' or node.style in ('other', 'block') or node.value is None:
        return None
    return node.value


def _is_yaml_string(node):
    """節點是 YAML 會讀成字串的純量：引號字串，或沒加引號但不是數字／布林／null、也不以 [ { 開頭的純量（v6.2.0+）。"""
    v = _str_value(node)
    if v is None:
        return False
    if node.style in ('double', 'single'):
        return True
    return not V2_NON_STR_PLAIN_RE.match(v) and v[:1] not in ('[', '{')


def _valid_date(s):
    m = V2_DATE_RE.match(s)
    if not m:
        return False
    import datetime
    try:
        datetime.date(int(m.group(1)), int(m.group(2)), int(m.group(3)))
    except ValueError:
        return False
    hh, mm, ss, tzh, tzm = m.group(4), m.group(5), m.group(6), m.group(7), m.group(8)
    if hh is not None and (int(hh) > 23 or int(mm) > 59 or (ss is not None and int(ss) > 59)):
        return False
    if tzh is not None and (int(tzh) > 23 or (tzm is not None and int(tzm) > 59)):
        return False
    return True


def check_contract_v2(fm_lines, base, rep):
    tree, _ = MiniYaml(fm_lines).parse_node(0, 0)
    if tree is None or tree.kind != 'map':
        return
    top = tree.value

    def at(line, col):
        return base + line, col + 1

    # 工單（或任何檔）的 waiting_user
    if 'waiting_user' in top:
        node, kl, kc = top['waiting_user']
        v = _str_value(node)
        if v is None or not V2_ID_RE['awaiting_user'][0].match(v):
            rep.add(*at(kl, kc), 'waiting-user', 'waiting_user 要寫成 "U-<數字>"')

    # 工單（或任何檔）的 deliverables（v6.10.0+）
    if 'deliverables' in top:
        check_deliverables(top['deliverables'], at, rep)

    # 工單（或任何檔）的 API 額度欄位（v6.12.0+）
    check_api_credit(top, at, rep)

    kind = top.get('schema_kind')
    if kind is None or _str_value(kind[0]) != 'tower-state':
        return

    if 'bat_contract' in top:
        node, kl, kc = top['bat_contract']
        if node.kind != 'scalar' or node.style != 'plain' or node.value is None or not V2_INT_RE.match(node.value):
            rep.add(*at(kl, kc), 'v2-type', 'bat_contract 要是整數（不加引號）')

    if 'inbox_features' in top:  # v6.2.0+：字串清單；不認得的值不報錯
        node, kl, kc = top['inbox_features']
        if node.kind != 'seq':
            rep.add(*at(kl, kc), 'v2-features', 'inbox_features 要是字串清單（例：["recommended", "dismiss"]）')
        else:
            for item in node.value:
                if not _is_yaml_string(item):
                    rep.add(*at(item.line, item.col), 'v2-features', 'inbox_features 的項目要是字串')

    if 'id_prefix' in top:  # v6.8.0+：頂層字串 ^[A-Z]{2,4}$；inbox_features 沒有 prefix 時讀者不理會（只提示）
        node, kl, kc = top['id_prefix']
        v = _str_value(node)
        if v is None or not _is_yaml_string(node) or not ID_PREFIX_RE.match(v):
            rep.add(*at(kl, kc), 'v2-id-prefix',
                    'id_prefix 要是 2～4 個大寫英文字母的字串，加引號（例 "XX"）；沒有前綴時不寫這個鍵')
        if 'prefix' not in _features(top):
            rep.warn(*at(kl, kc), 'v2-id-prefix-ignored',
                     'inbox_features 沒有 "prefix"，讀者不理會 id_prefix（只提示；CT 6.8.0 起 inbox_features 要含 "prefix"）')

    if 'next_ids' in top:
        node = top['next_ids'][0]
        if node.kind == 'map' and 'id_prefix' in node.value:  # v6.8.0+：id_prefix 只能在頂層
            _, il, ic = node.value['id_prefix']
            rep.add(*at(il, ic), 'v2-id-prefix-misplaced',
                    'id_prefix 要寫在 frontmatter 頂層（與 inbox_features 同層），不在 next_ids 底下；讀者只讀頂層')
        if node.kind == 'map':
            for key, (rx, shown) in (('user', V2_ID_RE['awaiting_user']), ('action', V2_ID_RE['user_actions'])):
                if key in node.value:
                    sub, kl, kc = node.value[key]
                    v = _str_value(sub)
                    if v is None or not rx.match(v):
                        rep.add(*at(kl, kc), 'v2-next-id', 'next_ids.%s 要寫成 "%s"' % (key, shown))

    for name in V2_LISTS:
        if name not in top:
            continue
        node, kl, kc = top[name]
        if node.kind == 'scalar' and node.value is None and node.style == 'plain':
            continue  # 空值 = 沒有項目
        if node.kind != 'seq':
            rep.add(*at(kl, kc), 'v2-type', name + ' 要是清單')
            continue
        if not node.value:  # v6.8.0+：空清單 [] 只提示（規則是沒有項目時不寫這個鍵；讀者當成沒有項目）
            rep.warn(*at(kl, kc), 'v2-empty-list', name + ' 是空清單；沒有項目時不寫這個鍵（只提示）')
            continue
        if len(node.value) > V2_LIMITS[name]:
            rep.warn(*at(kl, kc), 'v2-count', '%s 有 %d 筆，超過上限 %d（只警告；請先處理或移除過時項目）'
                     % (name, len(node.value), V2_LIMITS[name]))
        for item in node.value:
            if item.kind != 'map':
                rep.add(*at(item.line, item.col), 'v2-type', name + ' 的項目要是「鍵: 值」的 mapping')
                continue
            fields = item.value
            for req in V2_REQUIRED[name]:
                if req not in fields or _str_value(fields[req][0]) is None:
                    rep.add(*at(item.line, item.col), 'v2-missing', '%s 的項目缺少 %s' % (name, req))
            if 'id' in fields:
                v = _str_value(fields['id'][0])
                rx, shown = V2_ID_RE[name]
                if v is not None and not rx.match(v):
                    rep.add(*at(fields['id'][1], fields['id'][2]), 'v2-id', '%s 的 id 要符合 %s' % (name, shown))
            for key, limit in V2_LEN_LIMITS.items():
                if key not in fields:
                    continue
                sub, sl, sc = fields[key]
                if sub.kind != 'scalar':
                    rep.add(*at(sl, sc), 'v2-type', '%s 的 %s 要是字串' % (name, key))
                    continue
                v = _str_value(sub)
                if v is not None and len(v) > limit:
                    rep.add(*at(sl, sc), 'v2-length', '%s 的 %s 超過 %d 字（目前 %d 字）' % (name, key, limit, len(v)))
            codes = None  # awaiting_user 的選項代號（小寫）；None = options 不是可讀的清單
            n_opts = None  # awaiting_user 的選項項數；None = options 不是可讀的清單（v6.3.0+ 判斷 multi 用）
            if name == 'awaiting_user' and 'options' in fields:
                sub, sl, sc = fields['options']
                if sub.kind == 'scalar' and sub.value is None and sub.style == 'plain':
                    codes = set()
                    n_opts = 0
                elif sub.kind != 'seq':
                    rep.add(*at(sl, sc), 'v2-type', 'awaiting_user 的 options 要是清單（自由回答時寫 []）')
                else:
                    seen = set()
                    codes = seen
                    n_opts = len(sub.value)
                    for opt in sub.value:
                        v = _str_value(opt)
                        m = V2_OPTION_RE.match(v) if v is not None else None
                        if not m:
                            rep.add(*at(opt.line, opt.col), 'v2-option',
                                    '選項要寫成「<代號> <說明>」，代號是 1～3 個英數字')
                            continue
                        code = m.group(1).lower()
                        if code in seen:
                            rep.add(*at(opt.line, opt.col), 'v2-option', '同一筆的選項代號重複（不分大小寫）')
                        seen.add(code)
            if name == 'awaiting_user' and 'options' not in fields:
                codes = set()
                n_opts = 0
            is_multi = False  # v6.3.0+：這一筆是 multi: true
            if name == 'awaiting_user' and 'multi' in fields:  # v6.3.0+：布林（不加引號的 true／false）
                sub, sl, sc = fields['multi']
                mv = _str_value(sub)
                if sub.kind != 'scalar' or sub.style != 'plain' or mv is None or not V2_BOOL_RE.match(mv):
                    rep.add(*at(sl, sc), 'v2-multi', 'awaiting_user 的 multi 要是布林（不加引號的 true；單選題不必寫）')
                else:
                    is_multi = mv.lower() == 'true'
                    if is_multi and n_opts is not None and n_opts < 2:
                        rep.warn(*at(sl, sc), 'v2-multi-ignored',
                                 'options 少於 2 項時 multi: true 沒有意義，讀者會忽略（只提示；請拿掉 multi）')
            if name == 'awaiting_user' and 'recommended' in fields:  # v6.2.0+
                sub, sl, sc = fields['recommended']
                v = _str_value(sub)
                if not _is_yaml_string(sub):
                    rep.add(*at(sl, sc), 'v2-recommended',
                            'awaiting_user 的 recommended 要是字串（選項代號；數字代號也要加引號）')
                else:
                    # v6.3.0+：多個代號以「、」連接（只限 multi: true 的那一筆）
                    parts = v.split(IDEO_COMMA)  # 比對不去空白，同單一代號（v6.2.0）
                    if len(parts) > 1 and not is_multi:
                        rep.add(*at(sl, sc), 'v2-recommended',
                                'recommended 有多個代號時，該筆要寫 multi: true（單選題只放一個代號）')
                    if codes is None:
                        pass  # options 本身寫錯（已回報 v2-type），無從比對
                    elif not codes and n_opts == 0:
                        rep.add(*at(sl, sc), 'v2-recommended',
                                'options 是空清單（自由回答）時不寫 recommended')
                    elif any(p.lower() not in codes for p in parts):
                        rep.add(*at(sl, sc), 'v2-recommended',
                                'awaiting_user 的 recommended 有代號對不到同一筆 options 的代號（不分大小寫）；'
                                '有一個對不到就整個不寫這個鍵')
            if name == 'reminders':
                for key in ('due_at', 'last_at'):
                    if key in fields:
                        v = _str_value(fields[key][0])
                        if v is not None and not _valid_date(v):
                            rep.add(*at(fields[key][1], fields[key][2]), 'v2-date',
                                    'reminders 的 %s 不是可解析的 ISO 日期或日期時間' % key)

    if 'menu_open' in top:  # v6.4.0+
        check_menu_open(top, at, rep)


def _api_number(node):
    """v6.12.0+：不加引號的十進位數字 → float；其他（加了引號、不是數字、布林、null）→ None。"""
    if node is None or node.kind != 'scalar' or node.style != 'plain' or node.value is None:
        return None
    if not API_NUMBER_RE.match(node.value):
        return None
    return float(node.value)


def check_api_credit(top, at, rep):
    """v6.12.0+：工單 frontmatter 的 credit／api_max_budget_usd／api_model／api_cost_usd（權威 work-order-template.md
    § credit 與 API 額度欄位）。錯誤一律 api-credit；訊息只寫鍵名與規則，不印值。沒有這些鍵 = 不檢查（舊工單照舊通過）。"""
    if 'credit' in top:
        node, kl, kc = top['credit']
        v = _str_value(node)
        if v is None or not _is_yaml_string(node) or v not in API_CREDIT_VALUES:
            rep.add(*at(kl, kc), 'api-credit', 'credit 只收 api 或 subscription（小寫）；沒有這個鍵 = subscription')
    if 'api_max_budget_usd' in top:
        node, kl, kc = top['api_max_budget_usd']
        n = _api_number(node)
        if n is None:
            rep.add(*at(kl, kc), 'api-credit', 'api_max_budget_usd 要是數字（不加引號，例 3.92）')
        elif not (API_BUDGET_MIN <= n <= API_BUDGET_MAX):
            rep.add(*at(kl, kc), 'api-credit', 'api_max_budget_usd 要在 0.01～100 之間')
    if 'api_model' in top:
        node, kl, kc = top['api_model']
        v = _str_value(node)
        if v is None or not _is_yaml_string(node) or len(v) > API_MODEL_MAX or not API_MODEL_RE.match(v):
            rep.add(*at(kl, kc), 'api-credit',
                    'api_model 要是模型 id 字串：英數字開頭，只含英數字與 . _ : -，不超過 128 字')
    if 'api_cost_usd' in top:
        node, kl, kc = top['api_cost_usd']
        if _api_number(node) is None:
            rep.add(*at(kl, kc), 'api-credit', 'api_cost_usd 要是 ≥ 0 的數字（不加引號）')


def _deliverable_path_problem(p):
    """v6.10.0+：deliverables[].path 違反哪一條規則（回傳說明；沒問題回傳 None）。不回傳路徑本身。"""
    if p == '':
        return 'path 是空字串'
    if len(p) > DELIV_LEN['path']:
        return 'path 超過 %d 字（目前 %d 字）' % (DELIV_LEN['path'], len(p))
    if BS in p:
        return 'path 要用 / 分隔，不得有反斜線'
    if p.startswith('/'):
        return 'path 要是 repo 相對路徑，不得以 / 開頭'
    if DRIVE_RE.match(p):
        return 'path 不得含磁碟代號（例 D:）'
    segs = p.split('/')  # 6.10.0 起只擋路徑段：a..b.md 這類檔名可以
    if segs[0].startswith('~'):
        return 'path 的第一段不得以 ~ 開頭'
    if '..' in segs:
        return 'path 的路徑段不得是 ..'
    low = p.lower()
    if (low == CT_DIR or low.startswith(CT_DIR + '/')) and not low.startswith(CT_RESEARCH_DIR + '/'):
        return 'path 不得在 _ct-workorders/ 之下（_ct-workorders/research/ 之下除外）'
    return None


def check_deliverables(entry, at, rep):
    """v6.10.0+：工單 frontmatter 的 deliverables（權威 work-order-template.md § deliverables）。
    錯誤一律 deliverables；空清單或空值只提示 deliverables-empty-list（不併入狀態檔的 v2-empty-list）。訊息不印值。"""
    node, kl, kc = entry
    pos = at(kl, kc)
    if node.kind == 'scalar' and node.value is None and node.style == 'plain':
        rep.warn(*pos, 'deliverables-empty-list', 'deliverables 是空值；沒有項目時不寫這個鍵（只提示）')
        return
    if node.kind != 'seq':
        rep.add(*pos, 'deliverables', 'deliverables 要是清單（YAML block list，每筆以「- 」開頭）')
        return
    if not node.value:
        rep.warn(*pos, 'deliverables-empty-list', 'deliverables 是空清單；沒有項目時不寫這個鍵（只提示）')
        return
    if node.line == kl:  # [ ] 單行寫法：項目和鍵在同一行
        rep.add(*pos, 'deliverables', 'deliverables 要寫成 YAML block list（每筆一行「- 」），不用 [ ] 單行寫法')
        return
    if len(node.value) > DELIV_MAX:
        rep.add(*pos, 'deliverables', 'deliverables 有 %d 筆，超過上限 %d' % (len(node.value), DELIV_MAX))
    for item in node.value:
        ipos = at(item.line, item.col)
        if item.kind == 'scalar':  # 純字串簡寫 = { path: <字串> }（讀者接受；CT 一律寫 mapping）
            if not _is_yaml_string(item):
                rep.add(*ipos, 'deliverables', 'deliverables 的項目要是 mapping（path: …）或非空字串')
                continue
            why = _deliverable_path_problem(_str_value(item))
            if why:
                rep.add(*ipos, 'deliverables', why)
            continue
        if item.kind != 'map':
            rep.add(*ipos, 'deliverables', 'deliverables 的項目要是 mapping（path: …）或非空字串')
            continue
        fields = item.value
        for key, (_, fl, fc) in fields.items():
            if key not in DELIV_KEYS:
                hint = '（分類寫 categories，不收 category）' if key == 'category' else ''
                rep.add(*at(fl, fc), 'deliverables',
                        'deliverables 的項目有不認得的鍵；只收 path、summary、categories、series、version' + hint)
        if 'path' not in fields:
            rep.add(*ipos, 'deliverables', 'deliverables 的項目缺少 path')
        else:
            sub, sl, sc = fields['path']
            if not _is_yaml_string(sub):
                rep.add(*at(sl, sc), 'deliverables', 'deliverables 的 path 要是非空字串（加雙引號）')
            else:
                why = _deliverable_path_problem(_str_value(sub) or '')
                if why:
                    rep.add(*at(sl, sc), 'deliverables', why)
        for key in ('summary', 'version', 'series'):
            if key not in fields:
                continue
            sub, sl, sc = fields[key]
            if not _is_yaml_string(sub):
                rep.add(*at(sl, sc), 'deliverables', 'deliverables 的 %s 要是字串' % key)
                continue
            v = _str_value(sub)
            if key == 'series':
                if not SERIES_RE.match(v):
                    rep.add(*at(sl, sc), 'deliverables',
                            'deliverables 的 series 要符合 ^[a-z0-9][a-z0-9-]{0,79}$（小寫英數字與 -，≤ 80 字）')
            elif len(v) > DELIV_LEN[key]:
                rep.add(*at(sl, sc), 'deliverables',
                        'deliverables 的 %s 超過 %d 字（目前 %d 字）' % (key, DELIV_LEN[key], len(v)))
        if 'categories' in fields:
            sub, sl, sc = fields['categories']
            cats = sub.value if sub.kind == 'seq' else [sub]  # 讀者也接受單一字串
            for c in cats:
                if not _is_yaml_string(c):
                    rep.add(*at(c.line, c.col), 'deliverables', 'deliverables 的 categories 要是字串清單（或單一字串）')
                elif len(_str_value(c)) > DELIV_LEN['category']:
                    rep.add(*at(c.line, c.col), 'deliverables', 'deliverables 的 categories 每項不得超過 %d 字（目前 %d 字）'
                            % (DELIV_LEN['category'], len(_str_value(c))))


def _awaiting_ids(top):
    """awaiting_user 裡各筆的 id（字串）；awaiting_user 不存在或不是清單時回傳空集合。"""
    ids = set()
    if 'awaiting_user' not in top:
        return ids
    node = top['awaiting_user'][0]
    if node.kind != 'seq':
        return ids
    for item in node.value:
        if item.kind == 'map' and 'id' in item.value:
            v = _str_value(item.value['id'][0])
            if v is not None:
                ids.add(v)
    return ids


def _features(top):
    """inbox_features 的字串值；不存在或不是清單時回傳空集合（讀者規則：當作空陣列）。"""
    if 'inbox_features' not in top:
        return set()
    node = top['inbox_features'][0]
    if node.kind != 'seq':
        return set()
    return {_str_value(x) for x in node.value if _is_yaml_string(x)}


def check_menu_open(top, at, rep):
    """v6.4.0+：menu_open 是物件；ids 1～4 筆、每筆 ^U-\\d+$、都在 awaiting_user 裡、不重複；opened_at 是帶冒號時區的日期時間。
    格式錯 → v2-menu-open（FAIL，寫入端的錯，同 v2-recommended）；inbox_features 沒有 menu → v2-menu-open-ignored（只警告，讀者不理會它）。"""
    node, kl, kc = top['menu_open']
    pos = at(kl, kc)
    if node.kind == 'scalar' and node.style == 'other' and node.raw is not None and node.raw.startswith('{'):
        got = _split_flow(node.raw)  # { ids: [...], opened_at: "..." } 單行寫法：拆成「鍵: 值」逐行再讀
        node = MiniYaml(got[0]).parse_node(0, 0)[0] if got is not None and got[0] else None
        flow = True
    else:
        flow = False
    if node is None or node.kind != 'map':
        rep.add(*pos, 'v2-menu-open', 'menu_open 要是物件（ids、opened_at 兩個鍵）')
        return

    def where(entry):
        return pos if flow else at(entry[1], entry[2])

    fields = node.value
    if 'ids' not in fields:
        rep.add(*pos, 'v2-menu-open', 'menu_open 缺少 ids')
    else:
        sub = fields['ids'][0]
        if sub.kind != 'seq' or not 1 <= len(sub.value) <= MENU_IDS_MAX:
            rep.add(*where(fields['ids']), 'v2-menu-open', 'menu_open.ids 要是 1～%d 筆的清單' % MENU_IDS_MAX)
        else:
            known = _awaiting_ids(top)
            seen = set()
            for item in sub.value:
                v = _str_value(item)
                ipos = pos if flow else at(item.line, item.col)
                if v is None or not _is_yaml_string(item) or not V2_ID_RE['awaiting_user'][0].match(v):
                    rep.add(*ipos, 'v2-menu-open', 'menu_open.ids 的每一筆要寫成 "U-<數字>"')
                    continue
                if v in seen:
                    rep.add(*ipos, 'v2-menu-open', 'menu_open.ids 有重複的編號')
                elif v not in known:
                    rep.add(*ipos, 'v2-menu-open', 'menu_open.ids 的編號要同時在 awaiting_user 裡')
                seen.add(v)
    if 'opened_at' not in fields:
        rep.add(*pos, 'v2-menu-open', 'menu_open 缺少 opened_at' + MENU_TIME_HINT)
    else:
        sub = fields['opened_at'][0]
        v = _str_value(sub)
        m = V2_DATE_RE.match(v) if v is not None and _is_yaml_string(sub) else None
        if not m or m.group(4) is None or not MENU_TZ_RE.search(v) or not _valid_date(v):
            rep.add(*where(fields['opened_at']), 'v2-menu-open',
                    'menu_open.opened_at 要是帶冒號時區的日期時間（例 "2026-11-28T12:23:00+08:00"）' + MENU_TIME_HINT)
    if 'menu' not in _features(top):
        rep.warn(*pos, 'v2-menu-open-ignored',
                 'inbox_features 沒有 "menu"，讀者不理會 menu_open（只提示；CT 6.4.0 起 inbox_features 要含 "menu"）')


# ---------------------------------------------------------------- 檔案層

def split_frontmatter(text, rep, explicit):
    """回傳 (frontmatter 行, 第一行的行號) 或 None。"""
    has_bom = text.startswith(chr(0xFEFF))
    if has_bom:
        text = text[1:]
    lines = text.split('\n')
    lines = [ln[:-1] if ln.endswith('\r') else ln for ln in lines]
    if not lines or lines[0].rstrip(' \t') != '---':
        if explicit:
            rep.add(1, 1, 'no-frontmatter')
        return None
    if has_bom:
        rep.add(1, 1, 'bom')
    for idx in range(1, len(lines)):
        if lines[idx].rstrip(' \t') in ('---', '...'):
            return lines[1:idx], 2
    rep.add(1, 1, 'unclosed-frontmatter')
    return None


DUP_MSG = '重複的鍵 %s：第 %d 行已有，第 %d 行又寫一次（同一層 mapping 只能出現一次；BAT 的 YAML 解析會整份讀不到）'


def check_duplicate_keys(fm_lines, base, rep):
    """6.4.0+：任何 frontmatter 的同一層 mapping（頂層、巢狀、清單項目、{ } 單行）出現重複鍵 → duplicate-key（FAIL）。
    用本腳本的小型解析器，有沒有 PyYAML 都一樣（PyYAML 對重複鍵不報錯、靜默取後者）。看不懂時只警告 v2-skipped。"""
    try:
        mini = MiniYaml(fm_lines)
        tree, _ = mini.parse_node(0, 0)
        found = list(mini.dups)
        mini.walk_flow_maps(tree, found)
    except Exception as e:  # 小型解析器看不懂時不擋檢查，只記一行警告
        rep.warn(0, 0, 'v2-skipped', '重複鍵檢查略過（' + type(e).__name__ + '）')
        return
    for key, pl, pc, dl, dc in sorted(found, key=lambda x: (x[3], x[4])):
        rep.add(base + dl, dc + 1, 'duplicate-key', DUP_MSG % (key, base + pl, base + dl))
    # 6.5.2+：小型解析器看不懂的縮排不再靜默跳過（語法掃描沒抓到的才會走到這裡）
    for kind, il, ic, pl in mini.indent_issues:
        if kind == 'bad-indent' and pl is not None:
            rep.add(base + il, ic + 1, 'bad-indent', BAD_INDENT_MSG % (base + il, base + pl, '小型解析器判定'))
        elif kind == 'bad-indent':
            rep.add(base + il, ic + 1, 'bad-indent',
                    '第 %d 行縮排比同一層的鍵深，但上面沒有可以歸屬的鍵（BAT 的 YAML 解析會整份讀不到）' % (base + il))
        else:
            rep.warn(base + il, ic + 1, 'v2-skipped',
                     '第 %d 行的縮排看不懂，這一段的契約 v2 欄位與重複鍵沒有檢查（語法檢查照常）' % (base + il))


def _dup_loader(yaml, found):
    """6.4.0+：PyYAML 的 SafeLoader 加重複鍵偵測（補抓小型解析器看不懂的寫法）。"""
    class DupSafeLoader(yaml.SafeLoader):
        def construct_mapping(self, node, deep=False):
            if isinstance(node, yaml.MappingNode):
                seen = {}
                for knode, _ in node.value:
                    if knode.tag == 'tag:yaml.org,2002:merge':
                        continue
                    try:
                        k = self.construct_object(knode, deep=True)
                        hash(k)
                    except Exception:
                        continue
                    if k in seen:
                        found.append((str(k), seen[k].line, knode.start_mark.line, knode.start_mark.column))
                    else:
                        seen[k] = knode.start_mark
            return super().construct_mapping(node, deep)
    return DupSafeLoader


def yaml_check(fm_lines, line_base, rep):
    try:
        import yaml  # noqa: F401（選用）
    except ImportError:
        return False
    found = []
    try:
        doc = yaml.load('\n'.join(fm_lines), Loader=_dup_loader(yaml, found))
    except yaml.YAMLError as e:
        mark = getattr(e, 'problem_mark', None)
        problem = getattr(e, 'problem', None) or type(e).__name__
        if mark is not None:
            rep.add(line_base + mark.line, mark.column + 1, 'yaml-error', 'PyYAML 解析失敗：' + str(problem))
        else:
            rep.add(0, 0, 'yaml-error', 'PyYAML 解析失敗：' + str(problem))
        return True
    for key, pl, dl, dc in found:
        rep.add(line_base + dl, dc + 1, 'duplicate-key', DUP_MSG % (key, line_base + pl, line_base + dl))
    if doc is not None and not isinstance(doc, dict):
        rep.add(line_base, 1, 'not-mapping')
    return True


def check_file(path, explicit, use_yaml):
    rep = FileReport(path)
    try:
        with open(path, 'rb') as fh:
            raw = fh.read()
    except OSError as e:
        rep.add(0, 0, 'not-utf8', '讀檔失敗：' + type(e).__name__)
        return rep, True
    try:
        text = raw.decode('utf-8')
    except UnicodeDecodeError:
        rep.add(0, 0, 'not-utf8')
        return rep, True
    got = split_frontmatter(text, rep, explicit)
    if got is None:
        has_fm = bool(rep.items)
        return rep, has_fm
    fm_lines, base = got
    Scanner(fm_lines, base, rep).run()
    if not rep.items:
        check_duplicate_keys(fm_lines, base, rep)  # 6.4.0+：兩種模式都做，不靠 PyYAML
    if use_yaml and not rep.items:
        yaml_check(fm_lines, base, rep)
    if not rep.items:
        try:
            check_contract_v2(fm_lines, base, rep)
        except Exception as e:  # 小型解析器看不懂時不擋檢查，只記一行警告
            rep.warn(0, 0, 'v2-skipped', '契約 v2 欄位檢查略過（' + type(e).__name__ + '）')
    return rep, True


def collect(paths, recursive):
    """回傳 ([(檔案, 是否直接指定)], [不存在的路徑])。"""
    files, missing = [], []
    for raw in paths:
        if os.path.isfile(raw):
            files.append((raw, True))
        elif os.path.isdir(raw):
            if recursive:
                for root, dirs, names in os.walk(raw):
                    dirs[:] = sorted(d for d in dirs if not d.startswith('.'))
                    for name in sorted(names):
                        if name.lower().endswith('.md'):
                            files.append((os.path.join(root, name), False))
            else:
                for name in sorted(os.listdir(raw)):
                    p = os.path.join(raw, name)
                    if os.path.isfile(p) and name.lower().endswith('.md'):
                        files.append((p, False))
        else:
            missing.append(raw)
    return files, missing


def main(argv=None):
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding='utf-8')
        except (AttributeError, ValueError):
            pass
    ap = argparse.ArgumentParser(
        description='檢查 CT 寫的 YAML frontmatter（memory-protocol.md § YAML frontmatter 字串寫法與寫入後自檢）')
    ap.add_argument('paths', nargs='+', help='檔案或目錄（目錄檢查其中的 *.md）')
    ap.add_argument('-r', '--recursive', action='store_true', help='目錄連子目錄一起檢查')
    ap.add_argument('--no-yaml', action='store_true', help='不用 PyYAML 做完整解析')
    ap.add_argument('-v', '--verbose', action='store_true', help='通過的檔也列出')
    ap.add_argument('-q', '--quiet', action='store_true', help='只印結論')
    args = ap.parse_args(argv)

    files, missing = collect(args.paths, args.recursive)
    for raw in missing:
        print('ERROR 路徑不存在：' + raw, file=sys.stderr)
    if missing:
        return 2

    n_checked = n_skipped = n_bad_files = n_items = n_warn = 0
    yaml_used = False
    for path, explicit in files:
        rep, has_fm = check_file(path, explicit, not args.no_yaml)
        if not has_fm:
            n_skipped += 1
            continue
        n_checked += 1
        n_warn += len(rep.warnings)
        if rep.items or rep.warnings:
            if rep.items:
                n_bad_files += 1
                n_items += len(rep.items)
            if not args.quiet:
                print('## ' + path)
                for level, entries in (('FAIL', rep.items), ('WARN', rep.warnings)):
                    for line, col, code, msg in entries:
                        where = '第 %d 行第 %d 欄' % (line, col) if line else '（整檔）'
                        print('- %s %s %s：%s' % (level, code, where, msg))
        elif args.verbose and not args.quiet:
            print('## ' + path)
            print('- PASS')
    if not args.no_yaml:
        try:
            import yaml  # noqa: F401
            yaml_used = True
        except ImportError:
            yaml_used = False
    how = '另以 PyYAML 完整解析' if yaml_used else '只用標準函式庫檢查'
    if n_warn:
        how += '；警告 %d 處' % n_warn
    if n_bad_files:
        print('結論：FAIL（%d 檔有問題、共 %d 處；檢查 %d 檔、略過沒有 frontmatter 的 %d 檔；%s）'
              % (n_bad_files, n_items, n_checked, n_skipped, how))
        return 1
    print('結論：PASS（檢查 %d 檔、略過沒有 frontmatter 的 %d 檔；%s）' % (n_checked, n_skipped, how))
    return 0


if __name__ == '__main__':
    sys.exit(main())
