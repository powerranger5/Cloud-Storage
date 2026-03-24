from dotenv import load_dotenv
load_dotenv('default.env')
from backend.services.storage_service import StorageService
from contextlib import asynccontextmanager
from fastapi import FastAPI, Request, Depends, Body

@asynccontextmanager
async def lifespan(app: FastAPI):
    app.state.storage_service = StorageService()
    yield

app = FastAPI(lifespan=lifespan)


def get_storage_service(request: Request):
    return request.app.state.storage_service

@app.get("/get_storage_capacity")
async def get_storage_capacity(storage_service = Depends(get_storage_service)):
    return storage_service.get_storage_space_available()

@app.post("/store_data")
async def store_data(data: bytes = Body(...),folder_name: str = Body(...),
                     file_name: str = Body(...),storage_service: StorageService = Depends(get_storage_service)):
    return storage_service.store_data(
        data=data,
        folder_name=folder_name,
        file_name=file_name,
    )

@app.get("/fetch_data")
async def fetch_data(folder_name: str,file_name: str,
                     storage_service: StorageService = Depends(get_storage_service)):
    data = storage_service.fetch_data(
        folder_name=folder_name,
        file_name=file_name,
    )
    if data is None:
        return {"error": "File not found"}
    return {"data": data}

@app.get("/delete_data")
async def delete_data(folder_name: str,file_name: str,
                      storage_service: StorageService = Depends(get_storage_service)):
    success = storage_service.delete_data(
        folder_name=folder_name,
        file_name=file_name,
    )
    return {"status": "success" if success else "failed"}


@app.get("/get_folder_items")
async def get_folder_items(folder_name: str,storage_service: StorageService = Depends(get_storage_service)):
    return storage_service.return_files_and_folders_in_path(
        folder_name=folder_name,
    )
