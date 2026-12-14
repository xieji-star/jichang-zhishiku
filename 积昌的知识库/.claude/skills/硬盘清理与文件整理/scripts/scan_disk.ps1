# scan_disk.ps1 - Read-only disk scan for cleanup planning.
# Usage:
#   powershell -NoProfile -ExecutionPolicy Bypass -File scan_disk.ps1
#   powershell -NoProfile -ExecutionPolicy Bypass -File scan_disk.ps1 -Root "D:\path\to\sandbox"
# Rehearsal mode (-Root) only scans the given root and never touches real system locations.

param(
    [string]$Root = "",
    [int]$Top = 15
)

$ErrorActionPreference = 'SilentlyContinue'

function Format-Size([double]$Bytes) {
    if ($Bytes -ge 1GB) { return ('{0:N2} GB' -f ($Bytes / 1GB)) }
    if ($Bytes -ge 1MB) { return ('{0:N2} MB' -f ($Bytes / 1MB)) }
    if ($Bytes -ge 1KB) { return ('{0:N2} KB' -f ($Bytes / 1KB)) }
    return ('{0:N0} B' -f $Bytes)
}

function Get-DirSize([string]$Path) {
    if (-not (Test-Path -LiteralPath $Path)) { return -1 }
    $sum = 0
    $files = Get-ChildItem -LiteralPath $Path -Recurse -Force -File -ErrorAction SilentlyContinue
    foreach ($f in $files) { $sum += $f.Length }
    return $sum
}

Write-Output "=== Disk Scan (read-only) ==="
Write-Output ("Time: {0}" -f (Get-Date -Format 'yyyy-MM-dd HH:mm:ss'))
Write-Output ""

if ($Root -ne "") {
    Write-Output ("Mode: SANDBOX (Root = {0})" -f $Root)
    if (-not (Test-Path -LiteralPath $Root)) {
        Write-Output "ERROR: Root path not found."
        exit 1
    }
    Write-Output ""
    Write-Output ("--- Items under Root (Top {0} by size) ---" -f $Top)
    $rows = @()
    foreach ($c in (Get-ChildItem -LiteralPath $Root -Force -ErrorAction SilentlyContinue)) {
        $s = 0
        $t = 'FILE'
        if ($c.PSIsContainer) {
            $s = Get-DirSize $c.FullName
            $t = 'DIR'
        } else {
            $s = $c.Length
        }
        $rows += New-Object psobject -Property @{
            Name      = $c.Name
            Type      = $t
            SizeBytes = $s
            Size      = (Format-Size $s)
        }
    }
    $rows | Sort-Object SizeBytes -Descending | Select-Object -First $Top Name, Type, Size |
        Format-Table -AutoSize | Out-String -Width 200 | Write-Output
} else {
    Write-Output "Mode: REAL SYSTEM"
    Write-Output ""
    Write-Output "--- Volumes ---"
    $vrows = @()
    foreach ($v in (Get-Volume | Where-Object { $_.DriveLetter -ne $null })) {
        $size = 0
        $free = 0
        $pct = ''
        if ($v.Size -ne $null) { $size = [double]$v.Size }
        if ($v.SizeRemaining -ne $null) { $free = [double]$v.SizeRemaining }
        if ($size -gt 0) {
            $pct = ('{0:N0}%' -f (100.0 * ($size - $free) / $size))
        }
        $vrows += New-Object psobject -Property @{
            Drive   = ('{0}:' -f $v.DriveLetter)
            Label   = $v.FileSystemLabel
            FS      = $v.FileSystem
            Size    = (Format-Size $size)
            Free    = (Format-Size $free)
            UsedPct = $pct
        }
    }
    $vrows | Sort-Object Drive | Format-Table -AutoSize | Out-String -Width 200 | Write-Output

    Write-Output "--- Candidate cleanup locations ---"
    $cands = @()
    $cands += New-Object psobject -Property @{ Item = 'TEMP'; Path = $env:TEMP }
    $dlReg = Get-ItemProperty -Path 'HKCU:\Software\Microsoft\Windows\CurrentVersion\Explorer\User Shell Folders' -ErrorAction SilentlyContinue
    $dlPath = $null
    if ($dlReg -ne $null) { $dlPath = $dlReg.'{374DE290-123F-4565-9164-39C4925E467B}' }
    if ($dlPath) {
        $dlPath = [Environment]::ExpandEnvironmentVariables($dlPath)
    } else {
        $dlPath = Join-Path $env:USERPROFILE 'Downloads'
    }
    $cands += New-Object psobject -Property @{ Item = 'Downloads'; Path = $dlPath }
    foreach ($dl in (Get-Volume | Where-Object { $_.DriveLetter -ne $null })) {
        $cands += New-Object psobject -Property @{ Item = 'RecycleBin'; Path = ('{0}:\$Recycle.Bin' -f $dl.DriveLetter) }
    }
    $cands += New-Object psobject -Property @{ Item = 'VaultIntermediates'; Path = 'D:\积昌的知识库\资料库\中间文件' }

    $crows = @()
    foreach ($c in $cands) {
        $s = Get-DirSize $c.Path
        $txt = 'n/a'
        if ($s -ge 0) {
            $txt = Format-Size $s
        } else {
            $s = 0
        }
        $crows += New-Object psobject -Property @{
            Item      = $c.Item
            Path      = $c.Path
            Size      = $txt
            SizeBytes = $s
        }
    }
    $crows | Sort-Object SizeBytes -Descending | Select-Object Item, Path, Size |
        Format-Table -AutoSize | Out-String -Width 250 | Write-Output
}

Write-Output ""
Write-Output "=== Scan complete (no files changed) ==="
