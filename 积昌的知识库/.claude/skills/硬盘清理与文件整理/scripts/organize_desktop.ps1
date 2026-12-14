# organize_desktop.ps1 - Classify loose desktop files into the standard folder layout (desktop cleanup).
# Read-only preview:  -WhatIf
# Delete duplicate shortcuts (same name + same TargetPath as an archived copy): -RemoveDuplicateShortcuts
# Usage:
#   powershell -NoProfile -ExecutionPolicy Bypass -File organize_desktop.ps1 [-Path "E:\零件"] [-WhatIf] [-RemoveDuplicateShortcuts]
# The desktop path is resolved from the registry by default (User Shell Folders -> Desktop),
# because it may be redirected (e.g. E:\零件 on this machine).

param(
    [string]$Path = "",
    [switch]$WhatIf,
    [switch]$RemoveDuplicateShortcuts
)

$ErrorActionPreference = 'SilentlyContinue'
$VaultPath = 'D:\积昌的知识库'

# --- Resolve desktop path -----------------------------------------------------
if ($Path -eq "") {
    $reg = Get-ItemProperty -Path 'HKCU:\Software\Microsoft\Windows\CurrentVersion\Explorer\User Shell Folders' -ErrorAction SilentlyContinue
    $d = $null
    if ($reg -ne $null) { $d = $reg.Desktop }
    if ($d) {
        $Path = [Environment]::ExpandEnvironmentVariables($d)
    } else {
        $Path = [Environment]::GetFolderPath('Desktop')
    }
}
try {
    $resolved = (Resolve-Path -LiteralPath $Path -ErrorAction Stop).Path
} catch {
    Write-Output ("ERROR: Path not found: {0}" -f $Path)
    exit 1
}

# --- Safety guards ------------------------------------------------------------
if ($resolved.StartsWith($VaultPath, [System.StringComparison]::OrdinalIgnoreCase)) {
    Write-Output "REFUSED: The knowledge base is a red-line protected area (use Obsidian for vault moves)."
    exit 2
}
if ($resolved -match '^[A-Za-z]:\\?$') {
    Write-Output "REFUSED: Refusing to reorganize a whole drive root."
    exit 2
}
if ($resolved -eq $env:USERPROFILE) {
    Write-Output "REFUSED: Target is the user profile root, not a desktop folder."
    exit 2
}

$quick = Join-Path $resolved '00_常用快捷方式'
$pkg = Join-Path $resolved '02_安装包与工具'

$rules = @(
    @{ Dir = '01_开发与AI';   Pattern = '(?i)(antigravity|deepseek|qoder|cursor|visual studio|vs ?code|vscode|pycharm|intellij|idea|apifox|postman|git|python|anaconda|docker|wsl|claude|chatgpt|cc switch|gpt|code)' },
    @{ Dir = '02_办公与通讯'; Pattern = '(?i)(wechat|微信|^qq|qq\.|feishu|飞书|dingtalk|钉钉|weflow|zoom|word|excel|powerpoint|wps|xmind|ocs|obsidian)' },
    @{ Dir = '03_影音与剪辑'; Pattern = '(?i)(剪映|jianying|premiere|after effects|photoshop|davinci|达芬奇|酷狗|kugou|网易云|qq音乐|potplayer|vlc|obs)' },
    @{ Dir = '04_工具与系统'; Pattern = '(?i)(listary|everything|图吧|uu远程|todesk|向日葵|百度网盘|阿里云盘|学习通|大国工匠|手机助理|workbuddy)' },
    @{ Dir = '05_游戏与模拟器'; Pattern = '(?i)(mindustry|像素工厂|steam|epic|雷电|ldplayer|minecraft|原神|明日方舟|maa|mower)' }
)

$pkgExt = @('.apk', '.exe', '.msi', '.zip', '.7z', '.rar', '.bat', '.cmd', '.ps1')

function Get-LnkTarget {
    param($FilePath)
    try { return (New-Object -ComObject WScript.Shell).CreateShortcut($FilePath).TargetPath } catch { return '' }
}

Write-Output "=== Desktop Organize ==="
Write-Output ("Time   : {0}" -f (Get-Date -Format 'yyyy-MM-dd HH:mm:ss'))
Write-Output ("Desktop: {0}" -f $resolved)
Write-Output ("Mode   : {0}" -f $(if ($WhatIf) { 'WhatIf (no changes)' } else { 'EXECUTE' }))
Write-Output ""

# --- Index archived shortcuts (for duplicate detection) ----------------------
$archived = @{}
if (Test-Path -LiteralPath $quick) {
    foreach ($lnk in (Get-ChildItem -LiteralPath $quick -Recurse -Filter '*.lnk' -File -ErrorAction SilentlyContinue)) {
        $t = Get-LnkTarget $lnk.FullName
        if ($t) {
            $key = ($t.ToLower() + '|' + $lnk.BaseName.ToLower())
            if (-not $archived.ContainsKey($key)) { $archived[$key] = $lnk.FullName }
        }
    }
}

$moved = 0
$deleted = 0
$planned = 0
$dups = @()
$unknown = @()
$skipped = @()

foreach ($item in (Get-ChildItem -LiteralPath $resolved -Force -ErrorAction SilentlyContinue)) {
    if ($item.PSIsContainer) { continue }
    if ($item.Name -eq 'desktop.ini') { continue }
    if ($item.Attributes -band [System.IO.FileAttributes]::Hidden) { continue }
    if ($item.Attributes -band [System.IO.FileAttributes]::System) { continue }

    $ext = $item.Extension.ToLower()

    if ($ext -eq '.lnk') {
        $target = Get-LnkTarget $item.FullName
        $key = ($target.ToLower() + '|' + $item.BaseName.ToLower())
        if ($target -and $archived.ContainsKey($key)) {
            $dups += ("{0}  (same target & name as {1})" -f $item.Name, $archived[$key])
            if ($RemoveDuplicateShortcuts) {
                if ($WhatIf) {
                    $planned++
                    Write-Output ("WHATIF-DELETE-DUP: {0}" -f $item.Name)
                } else {
                    Remove-Item -LiteralPath $item.FullName -Force
                    if (-not (Test-Path -LiteralPath $item.FullName)) { $deleted++; Write-Output ("DELETED-DUP: {0}" -f $item.Name) }
                }
            }
            continue
        }
        $destDir = $null
        foreach ($r in $rules) {
            if ($item.BaseName -match $r.Pattern) { $destDir = Join-Path $quick $r.Dir; break }
        }
        if (-not $destDir) { $unknown += $item.Name; continue }
        $dest = Join-Path $destDir $item.Name
        if (Test-Path -LiteralPath $dest) { $skipped += ("{0}  (destination exists)" -f $item.Name); continue }
        if ($WhatIf) {
            $planned++
            Write-Output ("WHATIF-MOVE: {0} -> {1}" -f $item.Name, $destDir)
        } else {
            if (-not (Test-Path -LiteralPath $destDir)) { New-Item -ItemType Directory -Path $destDir -Force | Out-Null }
            Move-Item -LiteralPath $item.FullName -Destination $dest
            if ((Test-Path -LiteralPath $dest) -and -not (Test-Path -LiteralPath $item.FullName)) {
                $moved++
                Write-Output ("MOVED: {0} -> {1}" -f $item.Name, $destDir)
            } else {
                $skipped += ("{0}  (move failed)" -f $item.Name)
            }
        }
        continue
    }

    if ($pkgExt -contains $ext) {
        $dest = Join-Path $pkg $item.Name
        if (Test-Path -LiteralPath $dest) { $skipped += ("{0}  (destination exists)" -f $item.Name); continue }
        if ($WhatIf) {
            $planned++
            Write-Output ("WHATIF-MOVE: {0} -> {1}" -f $item.Name, $pkg)
        } else {
            if (-not (Test-Path -LiteralPath $pkg)) { New-Item -ItemType Directory -Path $pkg -Force | Out-Null }
            Move-Item -LiteralPath $item.FullName -Destination $dest
            if ((Test-Path -LiteralPath $dest) -and -not (Test-Path -LiteralPath $item.FullName)) {
                $moved++
                Write-Output ("MOVED: {0} -> {1}" -f $item.Name, $pkg)
            } else {
                $skipped += ("{0}  (move failed)" -f $item.Name)
            }
        }
        continue
    }

    $unknown += $item.Name
}

Write-Output ""
Write-Output ("Summary: moved={0} deletedDup={1} planned={2} duplicateFound={3} unknown={4} skipped={5}" -f $moved, $deleted, $planned, $dups.Count, $unknown.Count, $skipped.Count)
if ($dups.Count -gt 0) {
    Write-Output ""
    Write-Output "Duplicate shortcuts (same name + same TargetPath as an archived copy):"
    foreach ($d in $dups) { Write-Output ("  " + $d) }
    if (-not $RemoveDuplicateShortcuts) { Write-Output "  -> kept; rerun with -RemoveDuplicateShortcuts to delete them." }
}
if ($unknown.Count -gt 0) {
    Write-Output ""
    Write-Output "Unclassified (left untouched, review manually):"
    foreach ($u in $unknown) { Write-Output ("  " + $u) }
}
if ($skipped.Count -gt 0) {
    Write-Output ""
    Write-Output "Skipped:"
    foreach ($s in $skipped) { Write-Output ("  " + $s) }
}
