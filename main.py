import os

from mcp_server.tools.resources import get_cpu_usage, get_ram_usage
from mcp_server.tools.disk import get_disk_usage
from mcp_server.tools.processes import (
    get_top_cpu_processes,
    get_top_ram_processes
)
from mcp_server.tools.files import find_large_files, find_large_folders
from mcp_server.tools.system import get_system_info


def main():
    cpu_info = get_cpu_usage()
    ram_info = get_ram_usage()
    disk_info = get_disk_usage()
    top_ram = get_top_ram_processes()
    top_cpu = get_top_cpu_processes()
    path = os.path.expanduser("~/Downloads")
    system_info = get_system_info()

    print("=== CPU Bilgileri ===")
    print(f"CPU Kullanımı: %{cpu_info['percent']}")
    print(f"Fiziksel Çekirdek: {cpu_info['physical_cores']}")
    print(f"Mantıksal Çekirdek: {cpu_info['logical_cores']}")

    print("\n=== RAM Bilgileri ===")
    print(f"Toplam RAM: {ram_info['total_gib']} GiB")
    print(f"Kullanılan RAM: {ram_info['used_gib']} GiB")
    print(f"Kullanılabilir RAM: {ram_info['available_gib']} GiB")
    print(f"RAM Kullanımı: %{ram_info['percent']}")

    print("\n=== Disk Bilgileri ===")
    if "error" in disk_info:
        print(disk_info["error"])
    else:
        print(f"Toplam Disk: {disk_info['total_gib']} GiB")
        print(f"Kullanılan Disk: {disk_info['used_gib']} GiB")
        print(f"Boş Disk: {disk_info['free_gib']} GiB")
        print(f"Disk Doluluğu: %{disk_info['percent']}")

    print("\n=== En Fazla RAM Tüketen İşlemler ===")
    for process in top_ram:
        print(f"{process['name']} - {process['memory_mib']} MiB")

    print("\n=== En Fazla CPU Tüketen İşlemler ===")
    for process in top_cpu:
        print(f"{process['name']} - %{process['cpu_percent']}")

    print("\n=== En Büyük Dosyalar ===")
    large_files = find_large_files(path)

    if "error" in large_files:
        print(large_files["error"])
    else:
        for file in large_files:
            print(f"{file['name']} - {file['size_mib']} MiB")

    print("\n=== En Büyük Klasörler ===")
    large_folders = find_large_folders(path)

    if "error" in large_folders:
        print(large_folders["error"])
    else:
        for folder in large_folders:
            print(f"{folder['name']} - {folder['size_mib']} MiB")

    print("\n=== Sistem Bilgileri ===")
    print(f"İşletim Sistemi: {system_info['os']}")
    print(f"Sürüm: {system_info['os_release']}")
    print(f"Sistem Versiyonu: {system_info['os_version']}")
    print(f"Mimari: {system_info['architecture']}")
    print(f"İşlemci: {system_info['processor']}")
    print(f"Fiziksel Çekirdek: {system_info['physical_cores']}")
    print(f"Mantıksal Çekirdek: {system_info['logical_cores']}")
    print(f"Toplam RAM: {system_info['total_ram_gib']} GiB")


if __name__ == "__main__":
    main()