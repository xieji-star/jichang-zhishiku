#!/usr/bin/env python3
"""Read-only storage scanner (macOS + Windows + Linux).

Collects disk usage, system info, and per-directory size breakdowns for the
hot spots that typically eat disk, and emits one JSON blob to stdout for Claude
to interpret and classify. Auto-detects the OS and scans the right locations.

STRICTLY READ-ONLY: only sizes/lists/reads metadata. Never creates, moves, or
deletes anything.

Output shape (same on both OSes):
{
  "generated_at", "scan_seconds",
  "system": {os, build, arch, user, home, filesystem,
             disk_total, disk_used, disk_free, purgeable,
             disks: [{name, label, filesystem, type, total, used, free}]},
  "groups": { "<group>": [{name, path, size_kb, size_h}], ... },
  "drives": [                                  # Windows fixed local disks
    {name, label, filesystem, type, total, used, free,
     total_bytes, used_bytes, free_bytes,
     top: [{name, path, size_kb, size_h, partial?}],
     root_files: [{name, path, size_kb, size_h}],
     recycle_bin: {path, size_kb, size_h} | null,
     denied: ["path (reason)"], scan_seconds}
  ]
}

Usage:
    scan.py                  # all fixed local disks
    scan.py --drives D,E     # Windows: deep-scan only these fixed drives
"""
import json
import os
import shutil
import stat
import sys
import time
from concurrent.futures import ThreadPoolExecutor, as_completed

HOME = os.path.expanduser("~")
SCAN_ERRORS = set()
MAX_WARNINGS = 200


def note_error(msg):
    """Keep warnings useful without letting a denied tree flood the JSON."""
    if len(SCAN_ERRORS) < MAX_WARNINGS:
        SCAN_ERRORS.add(str(msg))


def human(kb):
    """KB number -> human string like '12.3 GB'."""
    n = float(kb) * 1024
    for unit in ("B", "KB", "MB", "GB", "TB"):
        if n < 1024 or unit == "TB":
            return f"{n:.1f} {unit}" if unit not in ("B", "KB") else f"{int(n)} {unit}"
        n /= 1024


# ======================================================================
# macOS
# ======================================================================
import re
import subprocess


def run(cmd, timeout=180):
    try:
        return subprocess.run(cmd, capture_output=True, text=True, timeout=timeout).stdout
    except Exception:
        return ""


def du_children(path, min_kb=51200, limit=40, same_volume=True):
    """Size every immediate child of `path` via du, sorted desc (macOS, Linux).

    same_volume=True skips mount points and nested mounts (macOS: another
    volume is another disk). Linux passes False: ZFS datasets and btrfs
    subvolumes are separate mounts that still use the same pool or disk.
    """
    if not os.path.isdir(path):
        return []
    results = []
    try:
        entries = sorted(os.listdir(path))
        parent_dev = os.stat(path).st_dev
    except PermissionError:
        return [{"name": "(permission denied)", "path": path,
                 "size_kb": 0, "size_h": "?", "denied": True}]
    for name in entries:
        if name in (".", ".."):
            continue
        child = os.path.join(path, name)
        if os.path.islink(child):
            continue
        try:
            if same_volume and os.lstat(child).st_dev != parent_dev:
                # A mount point (e.g. Xcode's FSKit CoreDevice/DeviceFS): its
                # contents live on another volume, not on this disk.
                note_error("已跳过挂载点（属于另一个卷，不占本盘空间）：" + child)
                continue
        except OSError:
            continue
        # -x: stay on this volume, so mounts nested deeper are not counted.
        out = run(["du", "-skx" if same_volume else "-sk", child], timeout=120)
        m = re.match(r"\s*(\d+)", out)
        if not m:
            continue
        kb = int(m.group(1))
        if kb < min_kb:
            continue
        results.append({"name": name, "path": child, "size_kb": kb, "size_h": human(kb)})
    results.sort(key=lambda r: r["size_kb"], reverse=True)
    return results[:limit]


MAC_TARGETS = [
    ("home", HOME, 102400),
    ("library", os.path.join(HOME, "Library"), 51200),
    ("caches", os.path.join(HOME, "Library/Caches"), 51200),
    ("containers", os.path.join(HOME, "Library/Containers"), 51200),
    ("group_containers", os.path.join(HOME, "Library/Group Containers"), 51200),
    ("app_support", os.path.join(HOME, "Library/Application Support"), 51200),
    ("applications", "/Applications", 102400),
    ("downloads", os.path.join(HOME, "Downloads"), 51200),
    ("dev_caches", None, 51200),
]

MAC_DEV_CACHE_PATHS = [
    "~/Library/Caches/pip", "~/Library/Caches/uv", "~/.cache", "~/.cargo",
    "~/.npm", "~/.pnpm-store", "~/.gradle", "~/.m2",
    "~/Library/Developer/Xcode/DerivedData", "~/Library/Developer/CoreSimulator",
    "~/Library/Developer/Xcode/iOS DeviceSupport", "~/Library/pnpm",
    "~/go/pkg", "~/.docker",
]


def dev_caches_macos():
    results = []
    for p in MAC_DEV_CACHE_PATHS:
        path = os.path.expanduser(p)
        if not os.path.isdir(path):
            continue
        try:
            if os.stat(path).st_dev != os.stat(os.path.dirname(path.rstrip("/"))).st_dev:
                note_error("已跳过挂载点（属于另一个卷，不占本盘空间）：" + path)
                continue
        except OSError:
            continue
        out = run(["du", "-skx", path], timeout=180)
        m = re.match(r"\s*(\d+)", out)
        if not m:
            continue
        kb = int(m.group(1))
        if kb < 51200:
            continue
        results.append({"name": os.path.basename(path.rstrip("/")) or path,
                        "path": path, "size_kb": kb, "size_h": human(kb)})
    results.sort(key=lambda r: r["size_kb"], reverse=True)
    return results


def system_info_macos():
    info = {}
    info["os"] = "macOS " + run(["sw_vers", "-productVersion"]).strip()
    info["build"] = run(["sw_vers", "-buildVersion"]).strip()
    arch = run(["uname", "-m"]).strip()
    brand = run(["sysctl", "-n", "machdep.cpu.brand_string"]).strip()
    info["arch"] = (f"Apple Silicon (arm64){' / ' + brand if brand else ''}"
                    if arch == "arm64" else f"{arch}{' / ' + brand if brand else ''}")
    info["user"] = os.environ.get("USER", "") or run(["whoami"]).strip()
    info["home"] = HOME
    total, used, free = "?", "?", "?"
    try:
        t, u, f = shutil.disk_usage("/")
        total, used, free = human(t // 1024), human(u // 1024), human(f // 1024)
    except Exception:
        pass
    info["disk_total"], info["disk_used"], info["disk_free"] = total, used, free
    dinfo = run(["diskutil", "info", "/"])
    fs = re.search(r"File System Personality:\s*(.+)", dinfo)
    info["filesystem"] = fs.group(1).strip() if fs else "APFS"
    pm = re.search(r"Purgeable Space:\s*([\d.,]+ \w+)", dinfo)
    info["purgeable"] = pm.group(1).strip() if pm else ""
    info["disk_name"] = "Macintosh HD"
    info["disks"] = [{"name": "Macintosh HD", "total": total, "used": used, "free": free}]
    return info


def scan_macos():
    system = system_info_macos()
    groups = {}
    for key, path, floor in MAC_TARGETS:
        groups[key] = dev_caches_macos() if key == "dev_caches" else du_children(path, min_kb=floor)
    return system, groups


# ======================================================================
# Windows  (stdlib only: os, shutil, ctypes)
# ======================================================================
def is_link(st):
    return stat.S_ISLNK(st.st_mode) or getattr(st, "st_reparse_tag", 0) in (0xA0000003, 0xA000000C)


def dir_size_bytes(path, sizes=None, stats=None):
    """Postorder traversal: no recursion, no junctions, reuse totals within one scan.

    `stats` is an optional dict; it receives {"errors": n} when parts of the
    tree could not be read, so callers can mark a size as partial instead of
    silently presenting an undercount as complete.
    """
    if sizes is None:
        sizes = {}
    path = os.path.abspath(path)
    stack = [(path, False)]
    children = {}
    while stack:
        current, visited = stack.pop()
        if current in sizes:
            continue
        if visited:
            size, subdirs = children.pop(current)
            sizes[current] = size + sum(sizes[p] for p in subdirs)
            continue
        size, subdirs = 0, []
        try:
            with os.scandir(current) as entries:
                for entry in entries:
                    try:
                        st = entry.stat(follow_symlinks=False)
                        if is_link(st):
                            continue
                        if stat.S_ISDIR(st.st_mode):
                            subdirs.append(entry.path)
                        elif stat.S_ISREG(st.st_mode):
                            size += st.st_size
                    except OSError as e:
                        note_error(e)
                        if stats is not None:
                            stats["errors"] = stats.get("errors", 0) + 1
        except OSError as e:
            note_error(e)
            if stats is not None:
                stats["errors"] = stats.get("errors", 0) + 1
        children[current] = (size, subdirs)
        stack.append((current, True))
        stack.extend((child, False) for child in subdirs if child not in sizes)
    return sizes[path]


def scandir_children(path, min_kb=51200, limit=40, sizes=None):
    """Size every immediate child of `path` via os.scandir. Windows."""
    if not path or not os.path.isdir(path):
        return []
    results = []
    try:
        entries = sorted(os.listdir(path))
    except PermissionError:
        return [{"name": "(permission denied)", "path": path,
                 "size_kb": 0, "size_h": "?", "denied": True}]
    for name in entries:
        child = os.path.join(path, name)
        try:
            if is_link(os.lstat(child)):
                continue
            kb = (os.path.getsize(child) if os.path.isfile(child)
                  else dir_size_bytes(child, sizes)) // 1024
        except (PermissionError, OSError):
            continue
        if kb < min_kb:
            continue
        results.append({"name": name, "path": child, "size_kb": kb, "size_h": human(kb)})
    results.sort(key=lambda r: r["size_kb"], reverse=True)
    return results[:limit]


DRIVE_TYPE_NAMES = {
    0: "unknown", 1: "no_root", 2: "removable", 3: "fixed",
    4: "network", 5: "cdrom", 6: "ramdisk",
}
DRIVE_FIXED = 3
FIXED_DRIVE_TOP_FLOOR_KB = 102400   # 100 MB: skip noise in drive rankings
FIXED_DRIVE_TOP_LIMIT = 24
FIXED_DRIVE_FILE_FLOOR = 512 * 1024 * 1024  # 512 MB root-level files
FIXED_DRIVE_WORKERS = 4


def drive_type_windows(root):
    try:
        import ctypes
        return int(ctypes.windll.kernel32.GetDriveTypeW(ctypes.c_wchar_p(root)))
    except Exception:
        return None


def volume_label_windows(root):
    """Volume label and filesystem name; empty strings when unavailable."""
    try:
        import ctypes
        label = ctypes.create_unicode_buffer(261)
        fs = ctypes.create_unicode_buffer(261)
        ok = ctypes.windll.kernel32.GetVolumeInformationW(
            ctypes.c_wchar_p(root), label, 261, None, None, None, fs, 261)
        if ok:
            return label.value.strip(), fs.value.strip()
    except Exception:
        pass
    return "", ""


def list_drives_windows():
    """Every accessible drive letter, for the capacity overview."""
    drives = []
    import string
    for letter in string.ascii_uppercase:
        root = f"{letter}:\\"
        if not os.path.exists(root):
            continue
        try:
            t, u, f = shutil.disk_usage(root)
        except Exception:
            continue
        dtype = drive_type_windows(root)
        label, fs = volume_label_windows(root)
        drives.append({"name": root, "label": label, "filesystem": fs,
                       "type": DRIVE_TYPE_NAMES.get(dtype, "unknown"),
                       "total": human(t // 1024), "used": human(u // 1024),
                       "free": human(f // 1024)})
    return drives


def list_fixed_drives_windows(only=None):
    """Fixed local disks only (GetDriveTypeW == DRIVE_FIXED).

    Removable/network/CD-ROM volumes are deliberately excluded from the deep
    per-drive scan: they are slow, can disappear mid-scan, and are not what
    "which disk is full" usually means. `only` is an optional set of drive
    letters (e.g. {"D", "E"}) used by scan.py --drives.
    """
    roots = []
    import string
    for letter in string.ascii_uppercase:
        if only and letter not in only:
            continue
        root = f"{letter}:\\"
        if os.path.exists(root) and drive_type_windows(root) == DRIVE_FIXED:
            roots.append(root)
    return roots


def scan_one_drive_windows(root, sizes=None):
    """Read-only top-level breakdown of one fixed drive.

    Returns name/label/capacity, the largest top-level directories, big files
    sitting directly in the drive root, the per-drive Recycle Bin size, and any
    directories that could not be read. Directory sizes are logical sizes: hard
    links, compression and filesystem overhead can make the real reclaimable
    amount smaller.
    """
    started = time.time()
    out = {
        "name": root, "label": "", "filesystem": "", "type": "fixed",
        "total": "?", "used": "?", "free": "?",
        "total_bytes": 0, "used_bytes": 0, "free_bytes": 0,
        "top": [], "root_files": [], "recycle_bin": None, "denied": [],
        "scan_seconds": 0,
    }
    try:
        t, u, f = shutil.disk_usage(root)
        out.update(total=human(t // 1024), used=human(u // 1024),
                   free=human(f // 1024), total_bytes=t, used_bytes=u, free_bytes=f)
    except OSError as e:
        out["denied"].append(f"{root}（{e.strerror or e}）")
        return out
    label, fs = volume_label_windows(root)
    out["label"], out["filesystem"] = label, fs

    try:
        with os.scandir(root) as it:
            entries = list(it)
    except OSError as e:
        out["denied"].append(f"{root}（{e.strerror or e}）")
        return out

    dirs, big_files = [], []
    for entry in entries:
        try:
            st = entry.stat(follow_symlinks=False)
            if is_link(st):
                continue
            if stat.S_ISDIR(st.st_mode):
                dirs.append(entry)
            elif stat.S_ISREG(st.st_mode) and st.st_size >= FIXED_DRIVE_FILE_FLOOR:
                kb = st.st_size // 1024
                big_files.append({"name": entry.name, "path": entry.path,
                                  "size_kb": kb, "size_h": human(kb)})
        except OSError as e:
            out["denied"].append(f"{entry.path}（{e.strerror or e}）")

    def measure(entry):
        try:
            with os.scandir(entry.path):
                pass  # readability check: dir_size_bytes swallows access errors
        except OSError as e:
            return entry.name, entry.path, None, 0, (e.strerror or str(e))
        stats = {"errors": 0}
        try:
            size = dir_size_bytes(entry.path, sizes, stats)
        except OSError as e:
            return entry.name, entry.path, None, 0, (e.strerror or str(e))
        return entry.name, entry.path, size, stats.get("errors", 0), None

    measured = []
    if dirs:
        with ThreadPoolExecutor(max_workers=min(FIXED_DRIVE_WORKERS, len(dirs))) as pool:
            futures = [pool.submit(measure, d) for d in dirs]
            for fut in as_completed(futures):
                measured.append(fut.result())

    for name, path, size, errors, err in measured:
        if err is not None:
            out["denied"].append(f"{path}（{err}）")
            continue
        if name.lower() == "$recycle.bin":
            kb = size // 1024
            out["recycle_bin"] = {"path": path, "size_kb": kb, "size_h": human(kb)}
            continue
        if size < FIXED_DRIVE_TOP_FLOOR_KB * 1024:
            continue
        kb = size // 1024
        item = {"name": name, "path": path, "size_kb": kb, "size_h": human(kb)}
        if errors:
            item["partial"] = True
        out["top"].append(item)

    out["top"].sort(key=lambda r: r["size_kb"], reverse=True)
    out["top"] = out["top"][:FIXED_DRIVE_TOP_LIMIT]
    big_files.sort(key=lambda r: r["size_kb"], reverse=True)
    out["root_files"] = big_files[:10]
    out["denied"] = out["denied"][:20]
    out["scan_seconds"] = round(time.time() - started, 1)
    return out


def scan_fixed_drives_windows(sizes=None, only=None):
    """Scan every fixed drive sequentially; each drive's top level in parallel."""
    system_root = (os.environ.get("SystemDrive", "C:") + "\\").upper()
    drives = []
    for root in list_fixed_drives_windows(only):
        print(f"扫描 {root} ...", file=sys.stderr, flush=True)
        # The C: cache is warmed by the targeted groups scan; reusing it avoids
        # walking the user profile twice. Other drives start with a fresh cache.
        use_cache = sizes if root.upper() == system_root else None
        info = scan_one_drive_windows(root, use_cache)
        print(f"完成 {root}（{info.get('scan_seconds', '?')}s）",
              file=sys.stderr, flush=True)
        drives.append(info)
    return drives


def system_info_windows():
    import platform
    info = {}
    info["os"] = platform.system() + " " + platform.release()
    info["build"] = platform.version()
    info["arch"] = os.environ.get("PROCESSOR_ARCHITECTURE", platform.machine())
    info["user"] = os.environ.get("USERNAME", "")
    info["home"] = os.environ.get("USERPROFILE", HOME)
    sysdrive = os.environ.get("SystemDrive", "C:") + "\\"
    total, used, free = "?", "?", "?"
    try:
        t, u, f = shutil.disk_usage(sysdrive)
        total, used, free = human(t // 1024), human(u // 1024), human(f // 1024)
    except Exception:
        pass
    info["disk_total"], info["disk_used"], info["disk_free"] = total, used, free
    info["filesystem"] = "NTFS"
    info["purgeable"] = ""
    info["disk_name"] = sysdrive
    info["disks"] = list_drives_windows()
    return info


def scan_windows(only_drives=None):
    profile = os.environ.get("USERPROFILE", HOME)
    local = os.environ.get("LOCALAPPDATA", os.path.join(profile, "AppData", "Local"))
    roaming = os.environ.get("APPDATA", os.path.join(profile, "AppData", "Roaming"))
    targets = [
        ("user_profile", profile, 102400),
        ("appdata_local", local, 51200),
        ("appdata_roaming", roaming, 51200),
        ("temp", os.environ.get("TEMP", os.path.join(local, "Temp")), 51200),
        ("downloads", os.path.join(profile, "Downloads"), 51200),
        ("program_files", os.environ.get("ProgramFiles", r"C:\Program Files"), 102400),
        ("program_files_x86", os.environ.get("ProgramFiles(x86)", r"C:\Program Files (x86)"), 102400),
    ]
    groups = {}
    sizes = {}
    for key, path, floor in targets:
        groups[key] = scandir_children(path, min_kb=floor, sizes=sizes)

    dev_paths = [
        os.path.join(profile, ".cache"), os.path.join(profile, ".npm"),
        os.path.join(profile, ".gradle"), os.path.join(profile, ".m2"),
        os.path.join(profile, ".nuget", "packages"), os.path.join(profile, ".cargo"),
        os.path.join(local, "pip", "Cache"), os.path.join(local, "Yarn"),
        os.path.join(local, "uv"), os.path.join(local, "ms-playwright"),
        os.path.join(local, "go-build"),
    ]
    dev = []
    for path in dev_paths:
        if not os.path.isdir(path):
            continue
        try:
            kb = dir_size_bytes(path, sizes) // 1024
        except (PermissionError, OSError):
            continue
        if kb < 51200:
            continue
        dev.append({"name": os.path.basename(path.rstrip("\\/")) or path,
                    "path": path, "size_kb": kb, "size_h": human(kb)})
    dev.sort(key=lambda r: r["size_kb"], reverse=True)
    groups["dev_caches"] = dev
    # Deep, read-only breakdown of every fixed local disk (C:, D:, E:, ...).
    drives = scan_fixed_drives_windows(sizes, only_drives)
    return system_info_windows(), groups, drives


# ======================================================================
# Linux (GNOME/Debian-family first; tested on Ubuntu 26.04 + ZFS)
# ======================================================================
def system_info_linux():
    import platform as _platform
    info = {}
    pretty = ""
    try:
        with open("/etc/os-release", encoding="utf-8") as f:
            for line in f:
                if line.startswith("PRETTY_NAME="):
                    pretty = line.split("=", 1)[1].strip().strip('"')
                    break
    except OSError:
        pass
    info["os"] = pretty or ("Linux " + _platform.release())
    info["build"] = _platform.release()
    arch = _platform.machine()
    brand = ""
    try:
        with open("/proc/cpuinfo", encoding="utf-8") as f:
            for line in f:
                if line.startswith("model name"):
                    brand = line.split(":", 1)[1].strip()
                    break
    except OSError:
        pass
    info["arch"] = f"{arch}{' / ' + brand if brand else ''}"
    info["user"] = os.environ.get("USER", "") or run(["whoami"]).strip()
    info["home"] = HOME
    disks, root = list_disks_linux()
    main_disk = next((d for d in disks if d["name"] == root), None)
    if main_disk:
        sizes = (main_disk["total"], main_disk["used"], main_disk["free"])
    else:
        # df unavailable/unparseable (e.g. BusyBox): fall back to the root filesystem.
        try:
            sizes = shutil.disk_usage("/")
        except OSError:
            sizes = None
    info["disk_total"], info["disk_used"], info["disk_free"] = (
        (human(v // 1024) for v in sizes) if sizes else ("?", "?", "?"))
    info["disks"] = [{"name": d["name"], "total": human(d["total"] // 1024),
                      "used": human(d["used"] // 1024),
                      "free": human(d["free"] // 1024)} for d in disks]
    fs = run(["findmnt", "-no", "FSTYPE", "/"]).strip()
    info["filesystem"] = fs or "unknown"
    info["purgeable"] = ""
    info["disk_name"] = root or "/"
    return info


def list_disks_linux():
    """One entry per real filesystem from GNU df (bytes), and the one holding /.

    - ZFS: datasets of a pool share its free space, and df Used is only what
      each dataset references itself (child datasets are separate mounts), so a
      pool's used is the sum over its mounted datasets and free counts once.
      Snapshots are not included.
    - A source listed more than once (btrfs subvolumes, bind mounts) is one
      filesystem and is counted once.
    Mounts under 10 MB used are noise. GNU df only; BusyBox yields nothing.
    """
    out = run(["df", "-B1", "--output=source,fstype,size,used,avail,target",
               "-x", "tmpfs", "-x", "devtmpfs", "-x", "squashfs", "-x", "overlay"])
    disks, root = {}, ""
    for line in out.splitlines()[1:]:
        parts = line.split(None, 5)
        if len(parts) < 6:
            continue
        src, fstype, target = parts[0], parts[1], parts[5]
        try:
            size, used, avail = (int(p) for p in parts[2:5])
        except ValueError:
            continue
        name = src.split("/")[0] if fstype == "zfs" else src
        if target == "/":
            root = name
        disk = disks.get(name)
        if disk is None:
            disks[name] = {"name": name, "used": used, "free": avail,
                           "total": used + avail if fstype == "zfs" else size}
        elif fstype == "zfs":
            disk["used"] += used
            disk["total"] = disk["used"] + disk["free"]
    kept = [d for d in disks.values() if d["used"] >= 10 * 1024 * 1024 or d["name"] == root]
    kept.sort(key=lambda d: d["used"], reverse=True)
    return kept, root


LINUX_TARGETS = [
    ("home", HOME, 102400),
    ("cache", os.path.join(HOME, ".cache"), 51200),
    ("local_share", os.path.join(HOME, ".local/share"), 51200),
    ("downloads", os.path.join(HOME, "Downloads"), 51200),
    ("system", "/var", 102400),
    ("tmp", "/tmp", 51200),
    ("dev_caches", None, 51200),
]

LINUX_DEV_CACHE_PATHS = [
    "~/.cache/pip", "~/.cache/uv", "~/.cache/huggingface",
    "~/.cache/ms-playwright", "~/.cache/Yarn", "~/.cache/google-cloud",
    "~/.cargo", "~/.rustup", "~/.npm", "~/.pnpm-store",
    "~/.gradle", "~/.m2", "~/.nuget/packages",
    "~/go/pkg", "~/.docker", "~/.conda", "~/.ollama",
    "~/.local/share/uv", "~/.local/share/pnpm", "~/.local/share/containers",
    "~/.local/share/Trash", "~/.vscode/extensions",
    "~/snap", "~/.cache",
]


def dev_caches_linux():
    results = []
    for p in LINUX_DEV_CACHE_PATHS:
        path = os.path.expanduser(p)
        if not os.path.isdir(path) or os.path.islink(path):
            continue
        out = run(["du", "-sk", path], timeout=180)
        m = re.match(r"\s*(\d+)", out)
        if not m:
            continue
        kb = int(m.group(1))
        if kb < 51200:
            continue
        results.append({"name": os.path.basename(path.rstrip("/")) or path,
                        "path": path, "size_kb": kb, "size_h": human(kb)})
    seen, dedup = set(), []
    for r in results:
        if r["path"] in seen:
            continue
        seen.add(r["path"])
        dedup.append(r)
    dedup.sort(key=lambda r: r["size_kb"], reverse=True)
    return dedup


def scan_linux():
    system = system_info_linux()
    groups = {}
    for key, path, floor in LINUX_TARGETS:
        groups[key] = (dev_caches_linux() if key == "dev_caches"
                       else du_children(path, min_kb=floor, same_volume=False))
    return system, groups


# ======================================================================
def drive_filter_arg():
    """Optional --drives D,E for Windows. Limits the deep per-drive scan only;
    the targeted system-drive groups scan still runs so the report keeps its
    main-disk context."""
    args = sys.argv[1:]
    if "--drives" not in args:
        return None
    i = args.index("--drives")
    if i + 1 >= len(args):
        return None
    letters = set()
    for part in args[i + 1].split(","):
        p = part.strip().upper().rstrip("\\").rstrip(":")
        if p:
            letters.add(p)
    return letters or None


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    try:
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass
    SCAN_ERRORS.clear()
    started = time.time()
    drives = []
    if sys.platform == "darwin":
        system, groups = scan_macos()
    elif sys.platform.startswith("win"):
        system, groups, drives = scan_windows(drive_filter_arg())
    elif sys.platform.startswith("linux"):
        system, groups = scan_linux()
    else:
        print(json.dumps({"error": "unsupported_platform", "platform": sys.platform,
                          "message": "scan.py supports macOS, Windows and Linux only."},
                         ensure_ascii=False))
        return
    data = {
        "generated_at": time.strftime("%Y-%m-%d %H:%M:%S"),
        "system": system,
        "groups": groups,
        "drives": drives,
        "scan_seconds": round(time.time() - started, 1),
        "warnings": sorted(SCAN_ERRORS),
    }
    print(json.dumps(data, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
