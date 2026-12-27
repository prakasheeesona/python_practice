from enum import Enum
from pathlib import Path
class OrderStatus(Enum):
    PENDING="pending"
    PROCESSING="processing"
    COMPLETED="completed"
    CANCELLED="cancelled"

status=OrderStatus.COMPLETED
path=Path("C://Users//praka//OneDrive//Desktop//git_push//python//python_practice//enum")
file_name=path/"enum1.py"
output_dir=path/"prakash1"
#output_dir.mkdir(parents=True,exist_ok=True)
print(output_dir.is_dir())
print(file_name.exists())
print(file_name.is_file())
print(status)
print(status.value)

def validate_input(file_path):
    if not file_name.is_file():
        raise FileNotFoundError
    return file_path

def prepare_output():
    output_dir.mkdir(parents=True,exist_ok=True)

input_file=validate_input(file_name)
prepare_output()
