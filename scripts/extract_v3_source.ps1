# 抽取信仰四寶原教材全文到 legacy_extracts，供逐課對照（非 SSOT）。
#   預設：v3 2024 參考稿 .doc + 最新主投影片 .ppt → v3_t{n}_doc.md / v3_t{n}_ppt.md
#   -Topics：「ppt 總合」裡該軌全部專題投影片 → v3_t{n}_topics/*.md ＋ _index.md（張數／字數總表）
# 需本機已裝 Word / PowerPoint。PowerPoint 數百張約 1–3 分鐘。
# Run: powershell -ExecutionPolicy Bypass -File scripts\extract_v3_source.ps1 -Track t2 [-Topics]
param(
    [Parameter(Mandatory = $true)][ValidateSet("t1", "t2", "t3", "t4")][string]$Track,
    [switch]$Topics,
    [string]$SourceDir = "C:\00 四重寶貝\00 四重寶貝 教材總合 v3 2024",
    [string]$TopicDir = "C:\00 四重寶貝\00 四重寶貝 ppt 總合"
)
$ErrorActionPreference = "Stop"
$root = Split-Path -Parent (Split-Path -Parent $MyInvocation.MyCommand.Path)
$outDir = Join-Path $root "docs\curriculum\legacy_extracts"
New-Item -ItemType Directory -Force $outDir | Out-Null
$utf8 = New-Object System.Text.UTF8Encoding($false)
$prefix = $Track.Substring(1)

function Clean([string]$s) {
    if (-not $s) { return "" }
    $s = $s -replace "[\r\v\u000B]", "`n" -replace "\u0007", " | " -replace "\u000C", "`n"
    return ($s -split "`n" | ForEach-Object { $_.TrimEnd() }) -join "`n"
}

function Header([System.IO.FileInfo]$f, [string]$kind) {
    return "# 原教材抽取 · $kind`n`n" +
        "> 來源：``$($f.FullName)``（$($f.LastWriteTime.ToString('yyyy-MM-dd'))）`n" +
        "> 由 scripts/extract_v3_source.ps1 -Track $Track 自動抽取；僅供對照，非 SSOT。簡體／錯字／經文出處上稿前須校對。`n`n"
}

function ShapeTexts($shape) {
    $out = @()
    if ($shape.Type -eq 6) {
        foreach ($g in $shape.GroupItems) { $out += ShapeTexts $g }
        return $out
    }
    if ($shape.HasTable) {
        $tb = $shape.Table
        for ($r = 1; $r -le $tb.Rows.Count; $r++) {
            $cells = @()
            for ($c = 1; $c -le $tb.Columns.Count; $c++) {
                $cells += (Clean $tb.Cell($r, $c).Shape.TextFrame.TextRange.Text) -replace "`n", " "
            }
            $out += "| " + ($cells -join " | ") + " |"
        }
        return $out
    }
    if ($shape.HasTextFrame -and $shape.TextFrame.HasText) {
        $t = (Clean $shape.TextFrame.TextRange.Text).Trim()
        if ($t) { $out += $t }
    }
    return $out
}

# 回傳 @(張數, 字數, 無字張數)
function Export-Ppt($pp, [System.IO.FileInfo]$file, [string]$outPath) {
    $sb = New-Object System.Text.StringBuilder
    $pres = $pp.Presentations.Open($file.FullName, -1, 0, 0)
    $count = $pres.Slides.Count
    $empty = 0
    try {
        foreach ($s in $pres.Slides) {
            [void]$sb.Append("## 投影片 $($s.SlideIndex)`n`n")
            $n = 0
            foreach ($sh in $s.Shapes) {
                foreach ($t in (ShapeTexts $sh)) { [void]$sb.Append("$t`n`n"); $n++ }
            }
            try {
                $note = (Clean $s.NotesPage.Shapes.Placeholders(2).TextFrame.TextRange.Text).Trim()
                if ($note) { [void]$sb.Append("> 備註：" + ($note -replace "`n", "`n> ") + "`n`n"); $n++ }
            } catch {}
            if ($n -eq 0) { $empty++ }
            if ($s.SlideIndex % 100 -eq 0) { Write-Host "  … $($file.Name) $($s.SlideIndex)/$count" }
        }
    } finally { $pres.Close() }
    $body = ($sb.ToString() -replace "(\n\s*){3,}", "`n`n").Trim()
    [IO.File]::WriteAllText($outPath, (Header $file "投影片（$count 張）") + $body + "`n", $utf8)
    return @($count, $body.Length, $empty)
}

if ($Topics) {
    $topicOut = Join-Path $outDir "v3_${Track}_topics"
    New-Item -ItemType Directory -Force $topicOut | Out-Null
    $list = Get-ChildItem -LiteralPath $TopicDir -File |
        Where-Object { $_.Name.StartsWith("$prefix ") -and $_.Extension -match '^\.pptx?$' } | Sort-Object Name
    if (-not $list) { throw "找不到 $Track 的專題投影片（$TopicDir）" }
    $rows = @()
    $pp = New-Object -ComObject PowerPoint.Application
    try {
        foreach ($f in $list) {
            $safe = ($f.BaseName -replace '[\\/:*?"<>|#]', '').Trim()
            $r = Export-Ppt $pp $f (Join-Path $topicOut "$safe.md")
            $rows += "| $safe | $($r[0]) | $($r[2]) | $($r[1]) | $($f.LastWriteTime.ToString('yyyy-MM-dd')) |"
            Write-Host ("topic → {0}（{1} 張，{2} 字）" -f $safe, $r[0], $r[1])
        }
    } finally { $pp.Quit() }
    $idx = "# $Track 專題投影片總表`n`n> 來源資料夾：``$TopicDir```n`n" +
        "| 檔案 | 張數 | 無字張數 | 字數 | 修改日 |`n|---|---|---|---|---|`n" + ($rows -join "`n") + "`n"
    [IO.File]::WriteAllText((Join-Path $topicOut "_index.md"), $idx, $utf8)
    exit 0
}

$files = Get-ChildItem -LiteralPath $SourceDir -File | Where-Object { $_.Name.StartsWith("$prefix ") }
$doc = $files | Where-Object { $_.Name -match '參考' -and $_.Extension -match '^\.docx?$' } |
    Sort-Object LastWriteTime -Descending | Select-Object -First 1
$ppt = $files | Where-Object { $_.Name -notmatch '參考' -and $_.Extension -match '^\.pptx?$' } |
    Sort-Object LastWriteTime -Descending | Select-Object -First 1
if (-not $doc -or -not $ppt) { throw "找不到 $Track 的參考稿或投影片（$SourceDir）" }

$word = New-Object -ComObject Word.Application
$word.Visible = $false
$word.DisplayAlerts = 0
try {
    $d = $word.Documents.Open($doc.FullName, $false, $true)
    $text = Clean $d.Content.Text
    $d.Close($false)
} finally { $word.Quit() }
$text = ($text -replace "(\n\s*){3,}", "`n`n").Trim()
$docOut = Join-Path $outDir "v3_${Track}_doc.md"
[IO.File]::WriteAllText($docOut, (Header $doc "參考稿 .doc") + $text + "`n", $utf8)
Write-Host ("doc  → {0}（{1} 字）" -f $docOut, $text.Length)

$pp = New-Object -ComObject PowerPoint.Application
try {
    $r = Export-Ppt $pp $ppt (Join-Path $outDir "v3_${Track}_ppt.md")
} finally { $pp.Quit() }
Write-Host ("ppt  → v3_${Track}_ppt.md（{0} 張，{1} 字）" -f $r[0], $r[1])
