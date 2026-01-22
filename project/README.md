# NS JSON Boundary Converter to CSV File
### Video Demo: [Youtube Link](https://www.youtube.com/watch?v=CS0fVFqiY9M)
### Description
This tool takes NS Boundary JSON file data and converts it into .csv files PNEZ format. It is designed to convert a single .json boundary file or a .batchpy file can convert multiple .json boundary files at once.

### How to use
1. In your terminal /cd into the folder containing project.py file and .json files.
2. Run python project.py.
3. Follow the prompt in the terminal to enter your .json file or a .batchpy file.
    1. The program will detect if its a single .json file or a .batchpy file.
4. The program will export the boundary as a .csv file format with the name in the .batchpy file or from the name of the .json file with the date concatenated to the end(yyyymmdd).

### How to Test
1. Download the test files from google drive link below
2. Put the files in the project folder
3. Should be able to run pytest test_project.py, if some tests fail, check that the string path variables in test_project.py lines 5-9 match the .json and .batchpy files.

### Link to Files Required for Testing
Boundary files have been edited and don't reflect actual property corners.\
[Test Files Download Link](https://drive.google.com/drive/folders/1Kc0eNPA_-TN0f6BtxAa_8VXih5RybWAg?usp=sharing)

### How to Create a .batchpy File

A .batchpy files is simply a .csv file with the .batchpy extension.\
It is a .json file path and the file name you want your .csv file to be called seperated by a comma.\
Each row is a new file path and file name.\
If the .json file is missing this program will through a FileNotFoundError, and will throw a ValueError if there isn't a file name for each path.\
Formatted .batchpy files like below:
>/workspaces/186669899/project/Boundary.json,Test1.csv\
>/workspaces/186669899/project/Boundary2.json,Test2.csv
