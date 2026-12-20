import csv
import os


def get_job_title_data():

    file_path = os.path.abspath(
        os.path.join(
            os.path.dirname(__file__),
            "..",
            "testData",
            "first_one.csv"
        )
    )

    with open(file_path, mode="r", encoding="utf-8-sig") as file:

        csv_reader = csv.DictReader(file)

        job_title_data = []

        for row in csv_reader:
            job_title_data.append((
                row["JobTitle"],
                row["Description"],
                row["Note"]
            ))

        return job_title_data