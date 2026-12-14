# clean_downloads.ps1 - List and empty the system Downloads folder (default C:\Users\<user>\Downloads).
# Usage:
#   powershell -NoProfile -ExecutionPolicy Bypass -File clean_downloads.ps1 [-WhatIf]
#   powershell -NoProfile -ExecutionPolicy Bypass -File clean_downloads.ps1 -Path "D:\sandbox\downloads" [-WhatIf]
# D:\download is protected (contains the dsh installer) and can never be targeted.

param(
    [string]$Path = "",
    [switch]$WhatIf
)

$ErrorActionPreference = 'SilentlyContinue'
$VaultPath = 'D:\积昌的知识库'

function Format-Size([double]$Bytes) {
    if ($Bytes -ge 1GB) { return ('{0:N2} GB' -f ($Bytes / 1GB)) }
    if ($Bytes -ge 1MB) { return ('{0:N2} MB' -f ($Bytes / 1MB)) }
    if ($Bytes -ge 1KB) { return ('{0:N2} KB' -f ($Bytes / 1KB)) }
    return ('{0:N0} B' -f $Bytes)
}

# Resolve the system Downloads folder (it may be redirected, e.g. E:\下载 on this machine).
if ($Path -eq "") {
    $reg = Get-ItemProperty -Path 'HKCU:\Software\Microsoft\Windows\CurrentVersion\Explorer\User Shell Folders' -ErrorAction SilentlyContinue
    $dl = $null
    if ($reg -ne $null) { $dl = $reg.'{374DE290-123F-4565-9164-39C4925E467B}' }
    if ($dl) {
        $Path = [Environment]::ExpandEnvironmentVariables($dl)
    } else {
        $Path = Join-Path $env:USERPROFILE 'Downloads'
    }
}

try {
    $resolved = (Resolve-Path -LiteralPath $Path -ErrorAction Stop).Path
} catch {
    Write-Output ("ERROR: Path not found: {0}" -f $Path)
    exit 1
}

# Safety guards ---------------------------------------------------------------
$vaultIntermediates = Join-Path $VaultPath '资料库\中间文件'
if ($resolved.StartsWith($VaultPath, [System.StringComparison]::OrdinalIgnoreCase) -and
    (-not $resolved.StartsWith($vaultIntermediates, [System.StringComparison]::OrdinalIgnoreCase))) {
    Write-Output "REFUSED: The knowledge base is a red-line protected area."
    exit 2
}
if ($resolved.StartsWith('D:\download', [System.StringComparison]::OrdinalIgnoreCase)) {
    Write-Output "REFUSED: D:\download is a protected folder (the dsh installer must be kept)."
    exit 2
}
if ($resolved -match '^[A-Za-z]:\\?$') {
    Write-Output "REFUSED: Refusing to empty a whole drive root."
    exit 2
}
if ($resolved -eq $env:USERPROFILE -or $resolved -eq [Environment]::GetFolderPath('Desktop') -or $resolved -eq [Environment]::GetFolderPath('MyDocuments')) {
    Write-Output "REFUSED: Target is a profile/Desktop/Documents root, not a downloads folder."
    exit 2
}

Write-Output "=== Downloads Clean ==="
Write-Output ("Time   : {0}" -f (Get-Date -Format 'yyyy-MM-dd HH:mm:ss'))
Write-Output ("Target : {0}" -f $resolved)
Write-Output ""

$children = @(Get-ChildItem -LiteralPath $resolved -Force -ErrorAction SilentlyContinue)
$total = 0
$fileCount = 0
$rows = @()
foreach ($c in $children) {
    $s = 0
    if ($c.PSIsContainer) {
        $s = 0
        foreach ($f in (Get-ChildItem -LiteralPath $c.FullName -Recurse -Force -File -ErrorAction SilentlyContinue)) { $s += $f.Length }
        $rows += New-Object psobject -Property @{ Name = $c.Name; Type = 'DIR'; SizeBytes = $s; Size = (Format-Size $s) }
    } else {
        $s = $c.Length
        $fileCount++
        $rows += New-Object psobject -Property @{ Name = $c.Name; Type = 'FILE'; SizeBytes = $s; Size = (Format-Size $s) }
    }
    $total += $s
}
Write-Output ("Items: {0} top-level entries, total {1}" -f $children.Count, (Format-Size $total))
$rows | Sort-Object SizeBytes -Descending | Select-Object -First 15 Name, Type, Size |
    Format-Table -AutoSize | Out-String -Width 200 | Write-Output

if ($WhatIf) {
    Write-Output "WhatIf: nothing deleted."
    exit 0
}
if ($children.Count -eq 0) {
    Write-Output "Folder is already empty."
    exit 0
}

$deleted = 0
$failed = 0
$failList = @()
foreach ($c in $children) {
    try {
        Remove-Item -LiteralPath $c.FullName -Recurse -Force -ErrorAction Stop
        $deleted++
    } catch {
        $failed++
        $failList += ($c.FullName + " | " + $_.Exception.Message)
    }
}
$remain = @(Get-ChildItem -LiteralPath $resolved -Force -ErrorAction SilentlyContinue).Count
Write-Output ""
Write-Output ("Deleted: {0} top-level entry(ies). Failed/locked: {1}. Remaining now: {2}." -f $deleted, $failed, $remain)
foreach ($f in $failList) { Write-Output ("SKIPPED: " + $f) }
if ($remain -eq 0) { Write-Output "RESULT: Downloads folder is empty." } else { Write-Output "WARNING: some entries remain (in use or access denied)." }
