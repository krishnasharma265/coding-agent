import os 
from pathlib import Path
from security.path_validator import validate_path

def list_directory(path):

    try:
        target=validate_path(path)

        if not target.is_dir():
            raise NotADirectoryError(path)

        directory=[]

        for item in target.iterdir():
            directory.append(
                {
                    "name":item.name,
                    "type":("symlink" if item.is_symlink()
                        else "directory" if item.is_dir()
                            else "file")
                }
            )

        return {
            "success":True,
            "path":path,
            "directory":directory
        }
    except Exception as e:

        return {
            "success": False,
            "error": str(e)
        }


def read_file(file_path:str):

    try:

        target=validate_path(file_path)
       

        if not target.is_file():
            raise FileNotFoundError(file_path)

        content=target.read_text(encoding="utf-8")

        print(content)
        return {
            "success": True,
            "path": file_path,
            "content":content
        }

    except Exception as e:

        return {
            "success": False,
            "error": str(e)
        }


def write_file(path:str,content:str):
    try:
        target=validate_path(path)

        
        target.parent.mkdir(parents=True,exist_ok=True)
        
        target.write_text(content,encoding="utf-8")

        return {
            "success":True,
            "path":path,
            "message":"File written successfully"
        }

    except Exception as e:

        return {
            "success": False,
            "error": str(e)
        }