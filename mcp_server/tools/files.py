import os

def find_large_files(path, limit=5):
    large_files = []

    if not os.path.isdir(path):
        return {"error": "Geçersiz klasör yolu."}

    for root, dirs, files in os.walk(path):
        for file in files:
            try:
                file_path = os.path.join(root, file)
                size = os.path.getsize(file_path)

                large_files.append({
                    "name": file,
                    "path": file_path,
                    "size_mib": round(size / (1024 ** 2), 2)
                })

            except OSError:
                continue

    large_files.sort(key=lambda x: x["size_mib"], reverse=True)

    return large_files[:limit]




def get_folder_size(path):
    total_size = 0

    for root, dirs, files in os.walk(path):
        for file in files:
            try:
                file_path = os.path.join(root, file)
                total_size += os.path.getsize(file_path)

            except OSError:
                continue

    return total_size





def find_large_folders(path, limit=5):
    folders = []

    if not os.path.isdir(path):
        return {"error": "Geçersiz klasör yolu."}

    try:
        for item in os.listdir(path):
            folder_path = os.path.join(path, item)

            if os.path.isdir(folder_path):
                size = get_folder_size(folder_path)

                folders.append({
                    "name": item,
                    "path": folder_path,
                    "size_mib": round(size / (1024 ** 2), 2)
                })

    except OSError:
        return {"error": "Klasörlere erişilemedi."}

    folders.sort(key=lambda x: x["size_mib"], reverse=True)

    return folders[:limit]











