# office_recover_scan.ps1 - Scan (and optionally restore) Office auto-recovery files.
# Usage:
#   powershell -NoProfile -ExecutionPolicy Bypass -File office_recover_scan.ps1 [-Root C:\Users\asus]
#   powershell -NoProfile -ExecutionPolicy Bypass -File office_recover_scan.ps1 -Root "D:\sandbox" -RecoveryDirs "D:\sandbox\ppt" -Restore -BackupDir "D:\sandbox\bak" -FallbackDir "D:\sandbox\out"
# Rules (confirmed by user 2026-12-05):
#   1) Original exists -> keep newest AND complete copy; if recovery wins, back up original first, then replace.
#   2) Recovery only     -> save under proper name (strip "的自动恢复保存版本" etc.) in the original's folder,
#                           or the fallback folder when the original folder cannot be inferred.
#   3) Cannot judge (corrupt/unknown integrity) -> keep both and report; never delete blindly.

param(
    [string]$Root = $env:USERPROFILE,
    [string[]]$RecoveryDirs = @(),
    [switch]$Restore,
    [string]$BackupDir = "",
    [string]$FallbackDir = "",
    [string]$LogPath = ""
)

$ErrorActionPreference = 'SilentlyContinue'
$VaultPath = 'D:\积昌的知识库'

try { Add-Type -AssemblyName System.IO.Compression } catch { }
try { Add-Type -AssemblyName System.IO.Compression.FileSystem } catch { }

function Format-Size([double]$Bytes) {
    if ($Bytes -ge 1GB) { return ('{0:N2} GB' -f ($Bytes / 1GB)) }
    if ($Bytes -ge 1MB) { return ('{0:N2} MB' -f ($Bytes / 1MB)) }
    if ($Bytes -ge 1KB) { return ('{0:N2} KB' -f ($Bytes / 1KB)) }
    return ('{0:N0} B' -f $Bytes)
}

function Get-RecoveredBase([string]$Name) {
    $base = [System.IO.Path]::GetFileNameWithoutExtension($Name)
    foreach ($p in @('的自动恢复保存版本', '自动恢复保存版本', '自动恢复', '暂时保存')) {
        $base = $base.Replace($p, '')
    }
    return $base.Trim().TrimEnd('_', '-', ' ')
}

# unknown = legacy/.asd (cannot verify), ok = valid OOXML zip, bad = corrupt/empty
function Test-Integrity([string]$Path) {
    $ext = [System.IO.Path]::GetExtension($Path).ToLower()
    if ($ext -eq '.asd') { return 'unknown' }
    if (-not (@('.docx', '.xlsx', '.pptx') -contains $ext)) { return 'unknown' }
    try {
        $fi = Get-Item -LiteralPath $Path -ErrorAction Stop
        if ($fi.Length -le 0) { return 'bad' }
        $fs = [System.IO.File]::Open($Path, [System.IO.FileMode]::Open, [System.IO.FileAccess]::Read, [System.IO.FileShare]::ReadWrite)
        $buf = New-Object byte[] 4
        $n = $fs.Read($buf, 0, 4)
        $fs.Close()
        if ($n -lt 4) { return 'bad' }
        if (-not ($buf[0] -eq 0x50 -and $buf[1] -eq 0x4B -and $buf[2] -eq 0x03 -and $buf[3] -eq 0x04)) { return 'bad' }
        $zip = [System.IO.Compression.ZipFile]::OpenRead($Path)
        $count = $zip.Entries.Count
        $zip.Dispose()
        if ($count -gt 0) { return 'ok' }
        return 'bad'
    } catch {
        return 'bad'
    }
}

function Find-Original([string]$FileName) {
    $hits = @()
    $found = Get-ChildItem -LiteralPath $Root -Recurse -Force -File -Filter $FileName -ErrorAction SilentlyContinue |
        Where-Object { $_.FullName -notmatch '\\AppData\\|\\node_modules\\|\\\.git\\' }
    foreach ($f in $found) { $hits += $f }
    return $hits
}

# Defaults -------------------------------------------------------------------
if ($RecoveryDirs.Count -eq 0) {
    $RecoveryDirs = @(
        (Join-Path $env:APPDATA 'Microsoft\Word'),
        (Join-Path $env:APPDATA 'Microsoft\Excel'),
        (Join-Path $env:APPDATA 'Microsoft\PowerPoint'),
        (Join-Path $env:LOCALAPPDATA 'Microsoft\Office\UnsavedFiles')
    )
}
if ($BackupDir -eq "") { $BackupDir = Join-Path $VaultPath '资料库\中间文件\备份\office_recovery' }
if ($FallbackDir -eq "") { $FallbackDir = [Environment]::GetFolderPath('Desktop') }
if ($LogPath -eq "") {
    $logDir = Join-Path $VaultPath '资料库\中间文件\日志'
    if (-not (Test-Path -LiteralPath $logDir)) { New-Item -ItemType Directory -Path $logDir -Force | Out-Null }
    $LogPath = Join-Path $logDir ('office_recovery_{0}.log' -f (Get-Date -Format 'yyyyMMdd_HHmmss'))
}
$logParent = Split-Path -Parent $LogPath
if ($logParent -ne "" -and -not (Test-Path -LiteralPath $logParent)) {
    New-Item -ItemType Directory -Path $logParent -Force | Out-Null
}

$logLines = New-Object System.Collections.ArrayList
[void]$logLines.Add(("=== Office recovery {0} | Root: {1} | Restore: {2} ===" -f (Get-Date -Format 'yyyy-MM-dd HH:mm:ss'), $Root, $Restore))

Write-Output "=== Office Auto-Recovery Scan ==="
Write-Output ("Time : {0}" -f (Get-Date -Format 'yyyy-MM-dd HH:mm:ss'))
Write-Output ("Root : {0}" -f $Root)
Write-Output ""

$officeProcs = Get-Process -Name WINWORD, EXCEL, POWERPNT -ErrorAction SilentlyContinue
if ($officeProcs) {
    $names = ($officeProcs | Select-Object -ExpandProperty ProcessName -Unique) -join ', '
    Write-Output ("WARNING: Office processes are running ({0}). Save and close the documents first; locked files will be skipped." -f $names)
    Write-Output ""
}

$extensions = @('.asd', '.doc', '.docx', '.xls', '.xlsx', '.ppt', '.pptx')
$recFiles = @()
foreach ($dir in $RecoveryDirs) {
    if (-not (Test-Path -LiteralPath $dir)) { continue }
    foreach ($f in (Get-ChildItem -LiteralPath $dir -Recurse -Force -File -ErrorAction SilentlyContinue)) {
        $ext = $f.Extension.ToLower()
        if (($extensions -contains $ext) -and (-not $f.Name.StartsWith('~$')) -and $f.Length -gt 0) {
            $recFiles += $f
        }
    }
}

Write-Output ("Recovery directories checked: {0}" -f (($RecoveryDirs | ForEach-Object { $_ }) -join ' | '))
Write-Output ("Recovery files found: {0}" -f $recFiles.Count)
Write-Output ""

if ($recFiles.Count -eq 0) {
    Write-Output "Nothing to recover."
    $logLines | Set-Content -LiteralPath $LogPath -Encoding UTF8
    Write-Output ("Log written: {0}" -f $LogPath)
    exit 0
}

$rows = @()
foreach ($rf in $recFiles) {
    $baseName = Get-RecoveredBase $rf.Name
    $ext = $rf.Extension
    $origName = $baseName + $ext
    $orig = $null
    $filtered = @(Find-Original $origName | Where-Object { $_.FullName -ne $rf.FullName })
    if ($filtered.Count -gt 0) { $orig = $filtered[0] }

    $recInt = Test-Integrity $rf.FullName
    $origPath = '(not found)'
    $origTime = ''
    $origInt = ''
    if ($orig -ne $null) {
        $origPath = $orig.FullName
        $origTime = $orig.LastWriteTime.ToString('yyyy-MM-dd HH:mm')
        $origInt = Test-Integrity $orig.FullName
    }
    $rows += New-Object psobject -Property @{
        RecoveryPath      = $rf.FullName
        ProperName        = $origName
        RecoveryTime      = $rf.LastWriteTime
        RecoverySize      = (Format-Size $rf.Length)
        Integrity         = $recInt
        OriginalPath      = $origPath
        OriginalTime      = $origTime
        OriginalIntegrity = $origInt
    }
    [void]$logLines.Add(("FOUND`t{0}`t{1}`tOriginal: {2}" -f $rf.FullName, $recInt, $origPath))
}

Write-Output "--- Recovery candidates ---"
$rows | Select-Object RecoveryPath, ProperName, @{n = 'RecTime'; e = { $_.RecoveryTime.ToString('yyyy-MM-dd HH:mm') }}, RecoverySize, Integrity, OriginalPath, OriginalTime, OriginalIntegrity |
    Format-Table -AutoSize | Out-String -Width 300 | Write-Output

if (-not $Restore) {
    Write-Output "LIST only. Re-run with -Restore to apply the rules above."
    $logLines | Set-Content -LiteralPath $LogPath -Encoding UTF8
    Write-Output ("Log written: {0}" -f $LogPath)
    exit 0
}

# Restore --------------------------------------------------------------------
$actions = New-Object System.Collections.ArrayList
foreach ($r in $rows) {
    if (-not (Test-Path -LiteralPath $r.RecoveryPath)) { continue }
    $rf = Get-Item -LiteralPath $r.RecoveryPath -ErrorAction SilentlyContinue
    if ($rf -eq $null) { continue }

    if ($r.OriginalPath -ne '(not found)') {
        $orig = Get-Item -LiteralPath $r.OriginalPath -ErrorAction SilentlyContinue
        if ($orig -eq $null) {
            [void]$actions.Add("SKIP (original disappeared): " + $rf.FullName)
            continue
        }
        $recInt = Test-Integrity $rf.FullName
        $origInt = Test-Integrity $orig.FullName
        $takeRecovery = $false
        $ambiguous = $false

        if ($recInt -eq 'bad') {
            $ambiguous = $true
        } elseif ($origInt -eq 'bad') {
            $takeRecovery = $true
        } elseif (($recInt -eq 'unknown') -or ($origInt -eq 'unknown')) {
            if ($rf.LastWriteTime -gt $orig.LastWriteTime) { $takeRecovery = $true } else { $ambiguous = $true }
        } else {
            if ($rf.LastWriteTime -gt $orig.LastWriteTime) { $takeRecovery = $true }
        }

        if ($ambiguous) {
            [void]$actions.Add("KEEP BOTH (needs manual check): " + $rf.FullName + " | " + $orig.FullName)
            [void]$logLines.Add("AMBIGUOUS`t" + $rf.FullName)
            continue
        }
        if ($takeRecovery) {
            if (-not (Test-Path -LiteralPath $BackupDir)) { New-Item -ItemType Directory -Path $BackupDir -Force | Out-Null }
            $stamp = Get-Date -Format 'yyyyMMdd_HHmmss'
            $bak = Join-Path $BackupDir ([System.IO.Path]::GetFileNameWithoutExtension($orig.Name) + '_' + $stamp + $orig.Extension)
            try {
                Copy-Item -LiteralPath $orig.FullName -Destination $bak -Force -ErrorAction Stop
                Copy-Item -LiteralPath $rf.FullName -Destination $orig.FullName -Force -ErrorAction Stop
            } catch {
                [void]$actions.Add("FAILED (copy error, original untouched): " + $orig.FullName + " | " + $_.Exception.Message)
                [void]$logLines.Add("FAILED`t" + $orig.FullName + "`t" + $_.Exception.Message)
                continue
            }
            $check = Test-Integrity $orig.FullName
            if ($check -eq 'bad') {
                Copy-Item -LiteralPath $bak -Destination $orig.FullName -Force
                [void]$actions.Add("FAILED (reverted from backup): " + $orig.FullName)
                [void]$logLines.Add("REVERTED`t" + $orig.FullName)
            } else {
                Remove-Item -LiteralPath $rf.FullName -Force -ErrorAction SilentlyContinue
                [void]$actions.Add("RESTORED over original: " + $orig.FullName + " (backup: " + $bak + ")")
                [void]$logLines.Add("RESTORED`t" + $orig.FullName + "`tbackup: " + $bak)
            }
        } else {
            Remove-Item -LiteralPath $rf.FullName -Force -ErrorAction SilentlyContinue
            [void]$actions.Add("REMOVED stale recovery: " + $rf.FullName + " (kept: " + $orig.FullName + ")")
            [void]$logLines.Add("REMOVED`t" + $rf.FullName)
        }
    } else {
        $recInt = Test-Integrity $rf.FullName
        if ($recInt -eq 'bad') {
            [void]$actions.Add("KEPT (corrupt recovery, not restored): " + $rf.FullName)
            [void]$logLines.Add("KEPT-BAD`t" + $rf.FullName)
            continue
        }
        if (-not (Test-Path -LiteralPath $FallbackDir)) { New-Item -ItemType Directory -Path $FallbackDir -Force | Out-Null }
        $dest = Join-Path $FallbackDir $r.ProperName
        if (Test-Path -LiteralPath $dest) {
            $b = [System.IO.Path]::GetFileNameWithoutExtension($r.ProperName)
            $e = [System.IO.Path]::GetExtension($r.ProperName)
            $dest = Join-Path $FallbackDir ($b + '_恢复_' + (Get-Date -Format 'yyyyMMdd') + $e)
        }
        try {
            Move-Item -LiteralPath $rf.FullName -Destination $dest -Force -ErrorAction Stop
            $note = ""
            if ($rf.Extension.ToLower() -eq '.asd') {
                $note = "  [.asd: open it in Word and Save As a normal document]"
            }
            [void]$actions.Add("SAVED AS NEW FILE: " + $dest + $note)
            [void]$logLines.Add("SAVED`t" + $dest)
        } catch {
            [void]$actions.Add("FAILED (move error): " + $rf.FullName + " | " + $_.Exception.Message)
            [void]$logLines.Add("FAILED`t" + $rf.FullName + "`t" + $_.Exception.Message)
        }
    }
}

Write-Output ""
Write-Output "--- Restore actions ---"
foreach ($a in $actions) { Write-Output $a }

$logLines | Set-Content -LiteralPath $LogPath -Encoding UTF8
Write-Output ("Log written: {0}" -f $LogPath)
