import csv
"""todo:
add persistence to the stages dictionary using a file type csv.
add tests to make sure it does the csv fully
after all done change back #inputs as its easier to make pytests without inputs.
"""
stages = {}

def addfromfile(filename="stage_file.csv"):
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
        pass
def stage_management(stageinput):
    while True:
        stageinput = stageinput.lower()
        #input("What do you want in stage management? add/view/update/delete/exit: ")
        print(stageinput)
        if stageinput == "add":
            add()

        elif stageinput == "view":
            view()

        elif stageinput == "update":
            update()

        elif stageinput == "delete":
            delete()

        elif stageinput == "exit":
            return ("Exiting the stage management system.")

        else:
            return ("Please try again. You can only add, view, update or delete.")

FIELDNAMES = ["Stage Name", "Stage Capacity", "Stage Location"]

def add(stname, stcap, stloc):
    try:
        stcap = int(stcap)
    except ValueError:
        return "Invalid input. Please enter a valid number for stage capacity."
    stages[stname] = {
        "Stage Name": stname,
        "Stage Capacity": stcap,
        "Stage Location": stloc,
    }
    write_csv(stages)
    return "added stage successfully"

def write_csv(stages, filename="stage_file.csv"):
    with open(filename, mode="w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDNAMES)
        writer.writeheader()
        writer.writerows(stages.values())
        
def view(stage_to_view):
    stage_to_view = stage_to_view
    #input("provide stage name to view: ")
    if stage_to_view == "All":
        result = ""
        for stage_name, stage_data in stages.items():
            result += (
                f"Stage Name: {stage_data['Stage Name']}, "
                f"Stage Capacity: {stage_data['Stage Capacity']}, "
                f"Stage Location: {stage_data['Stage Location']}\n"
            )
        return result

    if stage_to_view in stages:
        data = stages[stage_to_view]
        result = (
            f"Stage Name: {data['Stage Name']}, "
            f"Stage Capacity: {data['Stage Capacity']}, "
            f"Stage Location: {data['Stage Location']}"
        )
        return result


    return f"Stage not found: {stage_to_view} Please try agian."

def update(stage_to_change, stage_new_name, stage_new_cap, stage_new_loc):
    if stage_to_change not in stages:
        return f"Stage not found: {stage_to_change}"
    try:
        stage_new_cap = int(stage_new_cap)
    except ValueError:
        return "Invalid input. Please enter a valid number for stage capacity."
    del stages[stage_to_change]
    stages[stage_new_name] = {
        "Stage Name": stage_new_name,
        "Stage Capacity": stage_new_cap,
        "Stage Location": stage_new_loc,
    }
    write_csv(stages)
    return f"Updated {stage_to_change} name to {stage_new_name}."

def delete(stage_name_to_del):
    stage_name_to_del = stage_name_to_del
    #input ("Which stage would you like to delete?")
    try:
        stages.pop(stage_name_to_del)
        write_csv(stages)
        return "Successfully deleted"
    except KeyError:
        return "Nothing to delete"
        
if __name__ == "__main__":
    stage_management()