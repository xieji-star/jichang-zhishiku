# find_duplicates.ps1 - Find duplicate files by SHA256 content hash; keep the newest copy.
# Usage:
#   powershell -NoProfile -ExecutionPolicy Bypass -File find_duplicates.ps1 -Root "D:\data" [-Delete] [-MinSizeKB 1] [-LogPath "..."]
# Without -Delete it only lists the plan. Files are permanently removed (not sent to the Recycle Bin).

param(
    [Parameter(Mandatory = $true)][string]$Root,
    [switch]$Delete,
    [int]$MinSizeKB = 1,
    [string]$LogPath = ""
)

$ErrorActionPreference = 'SilentlyContinue'
$VaultPath = 'D:\积昌的知识库'

function Format-Size([double]$Bytes) {
    if ($Bytes -ge 1GB) { return ('{0:N2} GB' -f ($Bytes / 1GB)) }
    if ($Bytes -ge 1MB) { return ('{0:N2} MB' -f ($Bytes / 1MB)) }
    if ($Bytes -ge 1KB) { return ('{0:N2} KB' -f ($Bytes / 1KB)) }
    return ('{0:N0} B' -f $Bytes)
}

try {
    $resolved = (Resolve-Path -LiteralPath $Root -ErrorAction Stop).Path
} catch {
    Write-Output ("ERROR: Root not found: {0}" -f $Root)
    exit 1
}

# Safety guards -------------------------------------------------------------
# The vault itself is a red-line area, except its sanctioned 中间文件 (temp) subtree.
$vaultIntermediates = Join-Path $VaultPath '资料库\中间文件'
if ($resolved.StartsWith($VaultPath, [System.StringComparison]::OrdinalIgnoreCase) -and
    (-not $resolved.StartsWith($vaultIntermediates, [System.StringComparison]::OrdinalIgnoreCase))) {
    Write-Output "REFUSED: The knowledge base is a red-line protected area; this script will not scan or delete inside it."
    exit 2
}
if ($resolved -match '^[A-Za-z]:\\?$') {
    Write-Output "REFUSED: Refusing to scan a whole drive root. Pass a user data directory instead."
    exit 2
}

$mode = 'LIST only'
if ($Delete) { $mode = 'DELETE (permanent)' }
if ($LogPath -eq "") {
    $logDir = Join-Path $VaultPath '资料库\中间文件\日志'
    if (-not (Test-Path -LiteralPath $logDir)) { New-Item -ItemType Directory -Path $logDir -Force | Out-Null }
    $LogPath = Join-Path $logDir ('dedupe_{0}.log' -f (Get-Date -Format 'yyyyMMdd_HHmmss'))
}
$logParent = Split-Path -Parent $LogPath
if ($logParent -ne "" -and -not (Test-Path -LiteralPath $logParent)) {
    New-Item -ItemType Directory -Path $logParent -Force | Out-Null
}

Write-Output "=== Duplicate File Scan ==="
Write-Output ("Root : {0}" -f $resolved)
Write-Output ("Mode : {0}" -f $mode)
Write-Output ""

# Collect candidate files (same-size grouping happens next) -----------------
$minBytes = [int64]$MinSizeKB * 1024
$excludePattern = '\\node_modules\\|\\\.git\\|\$Recycle\.Bin|\\System Volume Information\\'
$files = Get-ChildItem -LiteralPath $resolved -Recurse -Force -File -ErrorAction SilentlyContinue |
    Where-Object { $_.Length -ge $minBytes -and $_.FullName -notmatch $excludePattern }
$sizeGroups = $files | Group-Object -Property Length | Where-Object { $_.Count -gt 1 }

# Hash-confirm each same-size group ----------------------------------------
$results = @()
$groupNo = 0
foreach ($g in $sizeGroups) {
    $byHash = @{}
    foreach ($f in $g.Group) {
        $h = (Get-FileHash -LiteralPath $f.FullName -Algorithm SHA256 -ErrorAction SilentlyContinue).Hash
        if (-not $h) { continue }
        if (-not $byHash.ContainsKey($h)) { $byHash[$h] = New-Object System.Collections.ArrayList }
        [void]$byHash[$h].Add($f)
    }
    foreach ($h in $byHash.Keys) {
        $set = @($byHash[$h])
        if ($set.Count -lt 2) { continue }
        $groupNo++
        # Newest first; ties go to the shallowest / shortest path.
        $sorted = @($set | Sort-Object `
                @{Expression = { $_.LastWriteTime }; Descending = $true }, `
                @{Expression = { $_.FullName.Length }; Descending = $false }, `
                @{Expression = { $_.FullName }; Descending = $false })
        for ($i = 0; $i -lt $sorted.Count; $i++) {
            $keep = ($i -eq 0)
            $results += New-Object psobject -Property @{
                Group = $groupNo
                Keep  = $keep
                Path  = $sorted[$i].FullName
                Size  = $sorted[$i].Length
                Time  = $sorted[$i].LastWriteTime
                Hash  = $h
            }
        }
    }
}

$logLines = New-Object System.Collections.ArrayList
[void]$logLines.Add(("=== Dedupe {0} | Root: {1} | Mode: {2} ===" -f (Get-Date -Format 'yyyy-MM-dd HH:mm:ss'), $resolved, $mode))

if ($results.Count -eq 0) {
    Write-Output "No duplicate files found."
    $logLines | Set-Content -LiteralPath $LogPath -Encoding UTF8
    Write-Output ("Log written: {0}" -f $LogPath)
    exit 0
}

$toDelete = @($results | Where-Object { -not $_.Keep })
$reclaim = 0
foreach ($d in $toDelete) { $reclaim += $d.Size }

Write-Output ("Duplicate groups: {0} | Spare copies: {1} | Reclaimable: {2}" -f $groupNo, $toDelete.Count, (Format-Size $reclaim))
Write-Output ""
Write-Output "--- Plan (KEEP = newest, DELETE = older/duplicate) ---"
$results | Sort-Object Group, @{Expression = { $_.Keep }; Descending = $true } |
    Select-Object Group, Keep, @{n = 'Size'; e = { Format-Size $_.Size }}, Time, Path |
    Format-Table -AutoSize | Out-String -Width 250 | Write-Output

foreach ($r in $results) {
    $tag = 'KEEP'
    if (-not $r.Keep) { $tag = 'DELETE' }
    [void]$logLines.Add(("{0}`t{1}`t{2}`t{3}" -f $tag, $r.Time.ToString('yyyy-MM-dd HH:mm:ss'), $r.Size, $r.Path))
}

$failed = 0
if ($Delete) {
    Write-Output "Deleting spare copies ..."
    foreach ($d in $toDelete) {
        try {
            Remove-Item -LiteralPath $d.Path -Force -ErrorAction Stop
            [void]$logLines.Add("DELETED`t" + $d.Path)
        } catch {
            $failed++
            [void]$logLines.Add("FAILED`t" + $d.Path + "`t" + $_.Exception.Message)
        }
    }
    $done = $toDelete.Count - $failed
    Write-Output ("Deleted: {0} file(s), approx {1} reclaimed. Failed: {2}." -f $done, (Format-Size $reclaim), $failed)
    if ($failed -gt 0) {
        Write-Output "Some files were locked or inaccessible; see log for the failure list."
    }
} else {
    Write-Output "LIST only. Re-run with -Delete to remove the spare copies."
}

$logLines | Set-Content -LiteralPath $LogPath -Encoding UTF8
Write-Output ("Log written: {0}" -f $LogPath)
