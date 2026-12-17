import os 
from pathlib import Path
from security.path_validator import validate_path
from collections import deque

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


def write_file(path:str,content:str,, overwrite: bool = False):
    try:
        target=validate_path(path)

        
        target.parent.mkdir(parents=True,exist_ok=True)

        mode="w" if overwrite else "x"

        with target.open(mode,encoding="utf-8") as file:
            file.write(content)
        
        # target.write_text(content,encoding="utf-8")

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


def create_directory(path,directory):

    try:
        target=validate_path(path)

        if not target.is_dir():
            raise NotADirectoryError(path)
        
        final_path = validate_path(
            str(Path(path) / directory)
        )

        final_path.mkdir(exist_ok=True)



        return {
            "success":True,
            "path":final_path,
            "message":"directory created successfully"
        }

    except Exception as e:

        return {
            "success": False,
            "error": str(e)
        }



def get_file_info(path):

    try:
        target=validate_path(path)

        if not target.is_file():
            raise FileNotFoundError(path)
            

        return {
            "success":True,
            "path":path,
            "info":{
                "file_size":f"{target.stat().st_size} byte",
                "file_name":target.name,
                "file_extension":target.suffix
            }
        }

    except Exception as e:
        return {
            "success":False,
            "error":str(e)
        }



def get_file_tree(path: str = "."):

    try:
        target = validate_path(path)
        workspace = validate_path(".")

        if not target.is_dir():
            raise NotADirectoryError(path)

        tree = []
        queue = deque([target])

        ignored = {
            ".git",
            ".venv",
            "__pycache__",
            "node_modules",
            ".pytest_cache"
        }

        while queue:

            current = queue.popleft()
            children = []

            for item in current.iterdir():

                if item.name in ignored:
                    continue

                relative_path = str(
                    item.relative_to(workspace)
                )

                if item.is_symlink():

                    children.append({
                        "name": item.name,
                        "path": relative_path,
                        "type": "symlink"
                    })

                    continue

                if item.is_dir():

                    children.append({
                        "name": item.name,
                        "path": relative_path,
                        "type": "directory"
                    })

                    queue.append(item)

                elif item.is_file():

                    children.append({
                        "name": item.name,
                        "path": relative_path,
                        "type": "file",
                        "extension": item.suffix
                    })

            tree.append({
                "parent": current.name,
                "path": str(
                    current.relative_to(workspace)
                ),
                "children": children
            })

        return {
            "success": True,
            "path": path,
            "tree": tree
        }

    except Exception as e:

        return {
            "success": False,
            "error": str(e)
        }

        