from pathlib import Path


class FileLoader:

    @staticmethod
    def get_files(folder_path):

        files = []

        for file in Path(folder_path).iterdir():

            if file.is_file():

                files.append(file)

        return files