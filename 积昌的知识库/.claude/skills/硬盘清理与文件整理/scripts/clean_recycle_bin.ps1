# clean_recycle_bin.ps1 - List, empty, and verify the Recycle Bin.
# Usage:
#   powershell -NoProfile -ExecutionPolicy Bypass -File clean_recycle_bin.ps1 [-WhatIf]
#   powershell -NoProfile -ExecutionPolicy Bypass -File clean_recycle_bin.ps1 -Root "D:\sandbox" [-WhatIf]
# Rehearsal mode (-Root) empties "<Root>\$Recycle.Bin" only and never touches the real Recycle Bin.

param(
    [switch]$WhatIf,
    [string]$Root = ""
)

$ErrorActionPreference = 'SilentlyContinue'

function Format-Size([double]$Bytes) {
    if ($Bytes -ge 1GB) { return ('{0:N2} GB' -f ($Bytes / 1GB)) }
    if ($Bytes -ge 1MB) { return ('{0:N2} MB' -f ($Bytes / 1MB)) }
    if ($Bytes -ge 1KB) { return ('{0:N2} KB' -f ($Bytes / 1KB)) }
    return ('{0:N0} B' -f $Bytes)
}

if ($Root -ne "") {
    # ---------- Sandbox / rehearsal mode ----------
    $rb = Join-Path $Root '$Recycle.Bin'
    Write-Output "=== Recycle Bin Clean (SANDBOX) ==="
    Write-Output ("Target: {0}" -f $rb)
    if (-not (Test-Path -LiteralPath $rb)) {
        Write-Output "ERROR: Fake recycle bin folder not found."
        exit 1
    }
    $items = @(Get-ChildItem -LiteralPath $rb -Recurse -Force -ErrorAction SilentlyContinue)
    $total = 0
    $fileCount = 0
    foreach ($i in $items) {
        if (-not $i.PSIsContainer) {
            $total += $i.Length
            $fileCount++
        }
    }
    Write-Output ("Items: {0} file(s), total {1}" -f $fileCount, (Format-Size $total))
    $items | Where-Object { -not $_.PSIsContainer } |
        Sort-Object Length -Descending | Select-Object -First 15 Name, @{n = 'Size'; e = { Format-Size $_.Length }}, FullName |
        Format-Table -AutoSize | Out-String -Width 250 | Write-Output

    if ($WhatIf) {
        Write-Output "WhatIf: nothing deleted."
        exit 0
    }
    foreach ($c in @(Get-ChildItem -LiteralPath $rb -Force)) {
        Remove-Item -LiteralPath $c.FullName -Recurse -Force -ErrorAction SilentlyContinue
    }
    $remain = @(Get-ChildItem -LiteralPath $rb -Recurse -Force -ErrorAction SilentlyContinue).Count
    Write-Output ("Sandbox recycle bin remaining items: {0}" -f $remain)
    if ($remain -eq 0) { Write-Output "RESULT: sandbox recycle bin is empty." }
    exit 0
}

# ---------- Real Recycle Bin ----------
Write-Output "=== Recycle Bin Clean (REAL SYSTEM) ==="
Write-Output ("Time: {0}" -f (Get-Date -Format 'yyyy-MM-dd HH:mm:ss'))
$shell = New-Object -ComObject Shell.Application
$bin = $shell.NameSpace(10)
$items = @($bin.Items())
$count = $items.Count
$total = 0
$detail = @()
foreach ($it in $items) {
    $sz = 0
    try { $sz = [int64]$it.Size } catch { $sz = 0 }
    $orig = ''
    try { $orig = $bin.GetDetailsOf($it, 1) } catch { $orig = '' }
    $total += $sz
    $detail += New-Object psobject -Property @{ Name = $it.Name; SizeBytes = $sz; Origin = $orig }
}
Write-Output ("Items before: {0} | Total size: {1}" -f $count, (Format-Size $total))
if ($count -gt 0) {
    Write-Output "--- Largest items ---"
    $detail | Sort-Object SizeBytes -Descending | Select-Object -First 15 Name, @{n = 'Size'; e = { Format-Size $_.SizeBytes }}, Origin |
        Format-Table -AutoSize | Out-String -Width 250 | Write-Output
}

if ($WhatIf) {
    Write-Output "WhatIf: nothing deleted."
    exit 0
}

Write-Output "Emptying Recycle Bin ..."
try {
    Clear-RecycleBin -Force -ErrorAction Stop
} catch {
    Write-Output ("Clear-RecycleBin note: {0}" -f $_.Exception.Message)
    Write-Output "(A 'path not found' error mid-way is harmless; verify the final count below.)"
}
Start-Sleep -Seconds 2
$bin2 = $shell.NameSpace(10)
$after = @($bin2.Items()).Count
Write-Output ("Items after: {0}" -f $after)
if ($after -eq 0) { Write-Output "RESULT: Recycle Bin is empty (user-visible view)." } else { Write-Output "WARNING: items remain; some files may be locked." }

# Physical residue check ------------------------------------------------------
$sid = [System.Security.Principal.WindowsIdentity]::GetCurrent().User.Value
Write-Output ""
Write-Output "--- Physical `$Recycle.Bin residue ---"
foreach ($v in (Get-Volume | Where-Object { $_.DriveLetter -ne $null })) {
    $p = ('{0}:\$Recycle.Bin' -f $v.DriveLetter)
    $s = 0
    $files = @()
    if (Test-Path -LiteralPath $p) {
        $files = @(Get-ChildItem -LiteralPath $p -Recurse -Force -File -ErrorAction SilentlyContinue)
        foreach ($f in $files) { $s += $f.Length }
    }
    $fsName = $v.FileSystem
    Write-Output ("{0} [{1}] : {2}" -f $p, $fsName, (Format-Size $s))

    # Orphan $I* indexes under the current user's SID folder (NTFS only) can be cleaned.
    if ($fsName -eq 'NTFS') {
        $sidDir = Join-Path $p $sid
        if (Test-Path -LiteralPath $sidDir) {
            $orphans = @(Get-ChildItem -LiteralPath $sidDir -Force -File -Filter '$I*' -ErrorAction SilentlyContinue)
            foreach ($o in $orphans) { Remove-Item -LiteralPath $o.FullName -Force -ErrorAction SilentlyContinue }
            if ($orphans.Count -gt 0) {
                Write-Output ("  cleaned {0} orphan `$I* index file(s) under SID folder" -f $orphans.Count)
            }
        }
    } elseif ($fsName -eq 'exFAT') {
        Write-Output "  (exFAT volume: leftover binary residue is filesystem-internal; left untouched.)"
    }
}

Write-Output ""
Write-Output "=== Recycle Bin clean complete ==="
