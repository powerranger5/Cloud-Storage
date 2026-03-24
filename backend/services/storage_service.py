import os
import shutil
from backend.log.log import log_warning, log_error, log_info



class StorageService:

    def __init__(self):
        self.drive_path = os.getenv('DRIVE_PATH')
        pass

    def get_storage_space_available(self):

        try:
            total_space, free_space, used_space = shutil.disk_usage(self.drive_path)

            return {
                'total_space': (total_space / (2 ** 30)),
                'free_space': (free_space / (2 ** 30)),
                'used_space': (used_space / (2 ** 30)),
            }
        except Exception as e:
            log_error(f"Failed to get storage space: {e}")
            return False

    def store_data(self, data: bytes, folder_name: str, file_name: str):
        if not data or file_name is None:
            log_error("No data provided or file name provided")
            return False

        folder_path = folder_name.replace("\\", "/")
        file_path = os.path.join(self.drive_path, folder_path)

        try:
            os.makedirs(file_path, exist_ok=True)
        except OSError as e:
            log_error(f"Failed to create directory {folder_path}: {e}")
            return False

        file_path = os.path.join(file_path, file_name)

        if os.path.exists(file_path):
            log_warning(f"File already exists at {file_path}")
            return "File already exists"

        return self._replace_or_upload_file(file_path=file_path, data=data)

    def fetch_data(self, folder_name: str, file_name: str):
        if not folder_name or not file_name:
            log_error("No folder name or file name provided")
            return False

        folder_path = folder_name.replace("\\", "/")
        file_path = os.path.join(self.drive_path, folder_path, file_name)

        if not os.path.exists(file_path):
            log_warning(f"File does not exist at {file_path}")
            return None

        try:
            with open(file_path, "rb") as file:
                data = file.read()
                log_info(f"Successfully fetched data from {file_path}")
                return data
        except OSError as e:
            log_error(f"Failed to read data from {file_path}: {e}")
            return None

    def delete_data(self, folder_name: str, file_name: str):
        if not folder_name or not file_name:
            log_error("No folder name or file name provided")
            return False

        folder_path = folder_name.replace("\\", "/")
        file_path = os.path.join(self.drive_path, folder_path, file_name)

        if not os.path.exists(file_path):
            log_warning(f"File does not exist at {file_path}")
            return False

        try:
            os.remove(file_path)
            log_info(f"Successfully deleted data from {file_path}")
            return True
        except OSError as e:
            log_error(f"Failed to delete data from {file_path}: {e}")
            return False

    def return_files_and_folders_in_path(self, folder_name: str = ''):

        full_folder_path = os.path.join(self.drive_path, folder_name)
        list_of_items = [(entry.name, "file" if entry.is_file() else "folder")
         for entry in os.scandir(full_folder_path)]
        return list_of_items

    def _replace_or_upload_file(self, file_path: str, data: bytes):
        if not file_path:
            log_error("No file path provided")
            return False

        try:
            with open(file_path, "wb") as file:
                file.write(data)
                log_info(f"Successfully stored data to {file_path}")
            return True
        except OSError as e:
            log_error(f"Failed to write data to {file_path}: {e}")
            return False
