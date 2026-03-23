from dotenv import load_dotenv
load_dotenv('default.env')
import services.storage_service as storage

if __name__ == '__main__':
    storage_service = storage.StorageService()
    storage_details = storage_service.get_storage_space_available()
    print(storage_details)
    file_data = open('app.log', 'rb').read()
    data = storage_service.fetch_data(folder_name='log', file_name='app.log')
    print(data)
    storage_service.delete_data(folder_name='log', file_name='app.log')
