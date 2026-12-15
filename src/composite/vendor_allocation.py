import csv
stages = {}
def stagefile(filename="stage_file.csv"):
    try:
        with open(filename, mode="r", newline="") as file:
            read = csv.DictReader(file)
            for row in read:
                stages[row["Stage Name"]] = {
                    "Stage Name": row["Stage Name"],
                    "Stage Capacity": int(row["Stage Capacity"]),
                    "Stage Location": row["Stage Location"],
                }
    except FileNotFoundError:
        return "no files found"
