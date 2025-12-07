import zipfile
import os

def list_zip_contents(zip_path):
    try:
        with zipfile.ZipFile(zip_path, 'r') as zip_ref:
            print(f"Contents of {zip_path}:")
            for file_info in zip_ref.infolist():
                print(f"- {file_info.filename} (size: {file_info.file_size} bytes)")
    except Exception as e:
        print(f"Error reading zip file: {e}")

if __name__ == "__main__":
    zip_path = "problem/Export.zip"
    if os.path.exists(zip_path):
        list_zip_contents(zip_path)
    else:
        print(f"File not found: {zip_path}")
