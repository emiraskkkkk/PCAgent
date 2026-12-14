from mcp.server import MCPServer
from mcp_server.tools import resources, disk, processes, files, system


mcp = MCPServer("PCAgent")


@mcp.tool()
def get_cpu_usage() -> dict:
    """CPU kullanım yüzdesini, fiziksel ve mantıksal çekirdek sayılarını getirir."""
    return resources.get_cpu_usage()


@mcp.tool()
def get_ram_usage() -> dict:
    """Toplam, kullanılan ve kullanılabilir RAM miktarını GiB cinsinden ve RAM kullanım yüzdesini getirir."""
    return resources.get_ram_usage()


@mcp.tool()
def get_disk_usage(path: str = "C:\\") -> dict:
    """Belirtilen diskin toplam kapasitesini, kullanılan ve boş alanını GiB cinsinden ve doluluk yüzdesini getirir."""
    return disk.get_disk_usage(path)


@mcp.tool()
def get_top_cpu_processes(limit: int = 5) -> list:
    """En fazla CPU tüketen işlemleri kullanım yüzdelerine göre büyükten küçüğe sıralar. Varsayılan olarak ilk 5 işlemi getirir."""
    return processes.get_top_cpu_processes(limit)


@mcp.tool()
def get_top_ram_processes(limit: int = 5) -> list:
    """En fazla RAM tüketen işlemleri bellek tüketimlerine göre büyükten küçüğe sıralar. Varsayılan olarak ilk 5 işlemi getirir."""
    return processes.get_top_ram_processes(limit)


@mcp.tool()
def find_large_files(path: str, limit: int = 5) -> list | dict:
    """Belirtilen klasör ve alt klasörlerindeki en büyük dosyaları boyutlarına göre sıralar. Dosya boyutlarını MiB cinsinden getirir."""
    return files.find_large_files(path, limit)


@mcp.tool()
def find_large_folders(path: str, limit: int = 5) -> list | dict:
    """Belirtilen klasörün doğrudan altındaki en büyük klasörleri içeriklerinin toplam boyutlarına göre sıralar."""
    return files.find_large_folders(path, limit)


@mcp.tool()
def get_system_info() -> dict:
    """İşletim sistemi, sürüm, işlemci mimarisi, çekirdek sayıları ve toplam RAM bilgilerini getirir."""
    return system.get_system_info()


if __name__ == "__main__":
    mcp.run()