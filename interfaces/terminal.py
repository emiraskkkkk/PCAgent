def show_header(tool_count):
    print("=" * 50)
    print("PCAgent".center(50))
    print("AI System Performance Assistant".center(50))
    print("=" * 50)
    print("MCP Server bağlantısı başarılı.")
    print(f"{tool_count} araç kullanıma hazır.")
    print("Çıkmak için 'exit' yazabilirsiniz.\n")


def show_step(step):
    print(f"\n[Karar Turu {step}]")


def show_tool(name, arguments):
    params = ", ".join(
        f"{key}={value!r}"
        for key, value in arguments.items()
    )

    print(f"\n  > {name}({params})")


def show_result(data):
    if "error" in data:
        print(f"    Hata: {data['error']}")
        return

    labels = {
        "percent": "Kullanım",
        "physical_cores": "Fiziksel Çekirdek",
        "logical_cores": "Mantıksal Çekirdek",
        "total_gib": "Toplam Kapasite",
        "used_gib": "Kullanılan Alan",
        "available_gib": "Kullanılabilir Alan",
        "free_gib": "Boş Alan",
        "os": "İşletim Sistemi",
        "os_release": "Sürüm",
        "os_version": "Sistem Versiyonu",
        "architecture": "Mimari",
        "processor": "İşlemci",
        "total_ram_gib": "Toplam RAM"
    }

    for key, value in data.items():
        if key == "processes":
            for i, process in enumerate(value, 1):
                name = process["name"] or "Bilinmeyen işlem"

                if "memory_mib" in process:
                    usage = f"{process['memory_mib']:.2f} MB"
                else:
                    usage = f"%{process['cpu_percent']:.2f}"

                print(f"    {i}. {name:<30} {usage}")

            if not value:
                print("    İşlem bulunamadı.")

        elif key in ("files", "folders"):
            for i, item in enumerate(value, 1):
                print(
                    f"    {i}. {item['name']:<35} "
                    f"{item['size_mib']:.2f} MB"
                )

            if not value:
                print("    Sonuç bulunamadı.")

        else:
            label = labels.get(key, key)

            if key.endswith("_gib"):
                value = f"{value:.2f} GB"

            elif key == "percent":
                value = f"%{value}"

            print(f"    {label:<22}: {value}")


def show_answer(text):
    text = text.replace("**", "")

    print("\n" + "-" * 50)
    print(f"PCAgent: {text}")
    print("-" * 50 + "\n")