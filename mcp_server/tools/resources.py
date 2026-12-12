import psutil



def get_cpu_usage():
    return {
        "percent": psutil.cpu_percent(interval=1),
        "physical_cores": psutil.cpu_count(logical=False),
        "logical_cores": psutil.cpu_count(logical=True)
    }


def get_ram_usage():
    ram = psutil.virtual_memory()

    return {
        "total_gib": round(ram.total / (1024 ** 3), 2),
        "used_gib": round(ram.used / (1024 ** 3), 2),
        "available_gib": round(ram.available / (1024 ** 3), 2),
        "percent": ram.percent
    }
