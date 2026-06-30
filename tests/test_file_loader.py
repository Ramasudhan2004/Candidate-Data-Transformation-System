from src.utils.file_loader import FileLoader

files = FileLoader.get_files("data/input")

for file in files:

    print(file)