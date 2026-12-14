from typing import Annotated

from mcp.server import MCPServer
from pydantic import Field

from mcp_server.tools import resources, disk, processes, files, system


mcp = MCPServer("PCAgent")

Limit = Annotated[int, Field(gt=0)]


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
    """Belirtilen diskin kapasitesini, kullanılan ve boş alanını ve doluluk yüzdesini getirir."""
    return disk.get_disk_usage(path)


@mcp.tool()
def get_top_cpu_processes(limit: Limit = 5) -> dict:
    """En fazla CPU tüketen işlemleri kullanım yüzdelerine göre sıralar."""
    return {
        "processes": processes.get_top_cpu_processes(limit)
    }


@mcp.tool()
def get_top_ram_processes(limit: Limit = 5) -> dict:
    """En fazla RAM tüketen işlemleri bellek tüketimlerine göre sıralar."""
    return {
        "processes": processes.get_top_ram_processes(limit)
    }


@mcp.tool()
def find_large_files(path: str, limit: Limit = 5) -> dict:
    """Belirtilen klasör ve alt klasörlerindeki en büyük dosyaları bulur."""
    result = files.find_large_files(path, limit)

    if isinstance(result, dict):
        return result

    return {"files": result}


@mcp.tool()
def find_large_folders(path: str, limit: Limit = 5) -> dict:
    """Belirtilen klasörün en büyük alt klasörlerini boyutlarına göre sıralar."""
    result = files.find_large_folders(path, limit)

    if isinstance(result, dict):
        return result

    return {"folders": result}


@mcp.tool()
def get_system_info() -> dict:
    """İşletim sistemi, sürüm, işlemci mimarisi, çekirdek sayıları ve toplam RAM bilgilerini getirir."""
    return system.get_system_info()


if __name__ == "__main__":
    mcp.run()