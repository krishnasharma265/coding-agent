from pathlib import Path

WORKSPACE=(Path(__file__).resolve().parents[2]/"workspace").resolve()

def validate_path(path:str) -> Path:
    requested_path=Path(path)

    if requested_path.is_absolute():
        raise PermissionError("Absolute paths are not allowed")

    target= (WORKSPACE/requested_path).resolve()

    if not target.is_relative_to(WORKSPACE):
        raise PermissionError("Access outside workspace is denied")

    return target

        