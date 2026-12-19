import platform
import socket
import os

try:
    import psutil
except ImportError:
    psutil = None

def get_system_snapshot():
    info = {
        'computer': platform.node() or socket.gethostname(),
        'os': f'{platform.system()} {platform.release()}',
        'version': platform.version(),
        'architecture': platform.architecture()[0],
        'machine': platform.machine(),
        'processor': platform.processor() or 'Tidak terdeteksi',
        'cpu_cores': os.cpu_count() or 0,
        'ram_total': None, 'ram_used': None, 'ram_percent': None,
        'drives': [],
    }
    if psutil:
        mem = psutil.virtual_memory()
        info['ram_total'], info['ram_used'], info['ram_percent'] = mem.total, mem.used, mem.percent
        for part in psutil.disk_partitions(all=False):
            try:
                usage = psutil.disk_usage(part.mountpoint)
                info['drives'].append({'device': part.device or part.mountpoint, 'total': usage.total, 'used': usage.used, 'percent': usage.percent})
            except (PermissionError, OSError):
                continue
    return info

def format_bytes(value):
    if value is None:
        return 'N/A'
    size = float(value)
    for unit in ('B', 'KB', 'MB', 'GB', 'TB'):
        if size < 1024 or unit == 'TB':
            return f'{size:.1f} {unit}'
        size /= 1024
    return f'{size:.1f} TB'