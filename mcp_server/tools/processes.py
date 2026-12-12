import psutil
import time

def get_top_ram_processes(limit=5):
    processes = []

    for process in psutil.process_iter(["pid", "name", "memory_info"]):
        info = process.info

        if info["memory_info"] is not None:
            memory = info["memory_info"].rss

            processes.append({
                "pid": info["pid"],
                "name": info["name"],
                "memory_mib": round(memory / (1024 ** 2), 2)
            })

    processes.sort(key=lambda x: x["memory_mib"], reverse=True)

    return processes[:limit]





def get_top_cpu_processes(limit=5):
    processes = []
    results = []

    for process in psutil.process_iter(["pid", "name"]):
        try:
            if process.pid == 0:
                continue

            process.cpu_percent()
            processes.append(process)

        except (psutil.NoSuchProcess, psutil.AccessDenied):
            continue

    time.sleep(1)

    cpu_count = psutil.cpu_count() or 1

    for process in processes:
        try:
            cpu = process.cpu_percent() / cpu_count

            results.append({
                "pid": process.pid,
                "name": process.info["name"],
                "cpu_percent": round(cpu, 2)
            })

        except (psutil.NoSuchProcess, psutil.AccessDenied):
            continue

    results.sort(key=lambda x: x["cpu_percent"], reverse=True)

    return results[:limit]

