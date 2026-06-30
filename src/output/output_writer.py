import os


class OutputWriter:

    @staticmethod
    def write(json_data, file_path):

        os.makedirs(

            os.path.dirname(file_path),

            exist_ok=True

        )

        with open(

            file_path,

            "w",

            encoding="utf-8"

        ) as file:

            file.write(json_data)