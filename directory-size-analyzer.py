import os

def get_size(start_path):
    total_size = 0

    for dirpath, dirnames, filenames in os.walk(start_path):
        for file in filenames:
            filepath = os.path.join(dirpath, file)

            try:
                total_size += os.path.getsize(filepath)
            except:
                pass

    return total_size


def find_largest_files(start_path, limit=10):
    files_data = []

    for dirpath, dirnames, filenames in os.walk(start_path):
        for file in filenames:
            filepath = os.path.join(dirpath, file)

            try:
                size = os.path.getsize(filepath)
                files_data.append((filepath, size))
            except:
                pass

    files_data.sort(key=lambda x: x[1], reverse=True)

    return files_data[:limit]


folder = input("Enter directory path: ")

if not os.path.exists(folder):
    print("Directory not found.")

else:
    total_size = get_size(folder)

    print("\n===== Analysis Report =====")
    print(f"Total Size: {total_size / (1024*1024):.2f} MB")

    print("\nLargest Files:\n")

    largest_files = find_largest_files(folder)

    for index, (filepath, size) in enumerate(largest_files, start=1):
        print(
            f"{index}. "
            f"{os.path.basename(filepath)} "
            f"- {size / (1024*1024):.2f} MB"
        )