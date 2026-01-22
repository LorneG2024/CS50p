import json
from datetime import datetime

def main():
    while True:
        try:
            # Get the file path from the user
            user_path, batch, csv_name = get_user_path()
            # Parse user file depending if its a batchpy file or not
            if batch != True:
                # try and open the file and parse if so
                parsed_data, err = open_and_parse_json(user_path)
                if err != FileNotFoundError:
                    # Export the boundary as a csv, let user name the file, got to check if its blank if it is add the current date and time so it doesn't overwrite
                    complete = export_boundary(parsed_data, csv_name)
                    if complete == 0:
                        print("Completed")
                    break
                else:
                    raise err
            else:
                # try and open the paths, parse and save csv file and continue until done.
                list_paths, list_filenames = batch_file_parse(user_path)
                for item in range(0, len(list_paths)):
                    parsed_data, err = open_and_parse_json(list_paths[item])
                    if err != FileNotFoundError:
                        # Export the boundary as a csv, let user name the file
                        complete = export_boundary(parsed_data, list_filenames[item])
                        if complete == 0:
                            print("Completed")
                        break
                    else:
                        raise err
                break
        except FileNotFoundError:
            print(f"ERROR: File not found at {user_path}, please retry")
        except ValueError:
            print("ERROR: In the batch file the number of paths doesn't equal the number of file names, please retry")


# parses the batchpy file into paths and filenames and return those 2 lists
def batch_file_parse(batchfile):
    """
    Parses the .batchpy file into a list of paths and filenames

    :param batchfile: This is the .batchpy file path from get_user_path()
    :type batchfile: str
    :raise FileNotFoundError: If a path in the .batchpy file doesn't exist
    :raise ValueError: If the amount of paths in the .batchpy file doesn't equal to the amount of csv file names
    :return: A tuple that includes a list of paths and a list of csv file names
    :rtype: Tuple
    """
    paths = []
    csv_filenames = []
    try:
        with open(batchfile, 'r') as lines:
            for line in lines:
                path, csv_filename = line.split(",")
                csv_filename = csv_filename.rstrip()
                paths.append(path)
                csv_filenames.append(csv_filename)
        return paths, csv_filenames
    except FileNotFoundError:
        # error raised to main function where it is dealt with
        raise FileNotFoundError
    except ValueError:
        # error raised to main function where it is dealt with
        raise ValueError


# Gets the user file, detects file extension type, collects name from the .json files and adds date.now to reduce overwrite chances
def get_user_path(mode=0,path=""):
    """
    Asks user for a file path and checks if the extension is a .json or .batchpy
    if not the correct file extension it requests the user to retry in a loop.

    :param mode: 0 = production; 1 = test mode
    :param path: used to pass a path for test purposes
    :type None:
    :raise None:
    :return: A list with 3 items, one of the file path, a boolean which is False if it's .json or True if it's a .batchpy file, and the file name to be used for export(only used if .json as .batchpy includes filenames)
    :rtype: List

    """
    while True:
        if mode == 0:
            input_path = input("Enter the path of the .json or .batchpy file: ")
        elif mode == 1:
            input_path = path

        if input_path.endswith(".json"):
            print("JSON file detected")
            x,y,z = input_path.rpartition('\\',)
            now = datetime.now().strftime("%Y%m%d")
            file_name = z.rstrip(".json") + now
            return [input_path, False, file_name]
        elif input_path.endswith(".batchpy"):
            print("Batch file detected")
            return [input_path, True, 0]
        else:
            print("Wrong path or no file extension, please retry")
            if mode == 1:
                raise FileNotFoundError

# Checks if the file can be opened, opens file and parses JSON, returns error if file not found
def open_and_parse_json(path):
    """
    Parses a json file from a file path

    :param path: File path from user or a line from .batchpy file
    :type path: str
    :raise FileNotFoundError: If file can't be found from the path param
    :raise FileExistsError: If file can be found and json parsed
    :return: List of length = 2, len[0] is the parsed json data object from json.load() or int of 0 if FileNotFoundError, len[1] is the thrown error
    :rtype: List
    """
    try:
        with open(path) as file:
            parsed_data = json.load(file)
        return [parsed_data, FileExistsError]
    except FileNotFoundError:
        return [0, FileNotFoundError]

# main export to csv file


def export_boundary(json_data, filename):
    """
    Creates a csv file from file name param and writes the coordinates found in the json_data param in the PNEZ format type

    :param json_data: JSON data object from json.load()
    :param filename: The name the user wants the created csv file to be called, this function adds .csv ending if the filename doesn't include the .csv file extension
    :type json_data: JSON data object
    :type filename: str
    :raise None: Might be an error if the bdy.write fails but its not caught
    :return: Int = 0 to show complete, also it exports the .csv file
    :rtype: Int
    """
    if not filename.endswith('.csv'):
        filename += ".csv"
    # Export the boundary to a CSV file
    with open(filename, "w") as bdy:
        # Header for the CSV file
        bdy.write("ID,Northing,Easting,Elevation\n")
        pt_num = 0
        for row in json_data["features"][0]['geometry']['rings'][0]:
            # Coordinates for each point
            # ID is pt_num, Northing is row[1], Easting is row[0], Elevation is 0 because it is irrelevant but needed
            # in for the CAD import
            bdy.write(f"{pt_num},{row[1]},{row[0]},0\n")
            pt_num += 1
        print(f"Boundary exported to {filename}")
    return(0)



if __name__ == "__main__":
        main()
        