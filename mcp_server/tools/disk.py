import psutil

def get_disk_usage(path="C:\\"):
    try:
        disk = psutil.disk_usage(path)

        return {
            "total_gib": round(disk.total / (1024 ** 3), 2),
            "used_gib": round(disk.used / (1024 ** 3), 2),
            "free_gib": round(disk.free / (1024 ** 3), 2),
            "percent": disk.percent
        }

    except FileNotFoundError:
        return {"error": "Belirtilen disk bulunamadı."}

    except PermissionError:
        return {"error": "Diske erişim izni yok."}

    except OSError:
        return {"error": "Disk bilgileri alınamadı."}
