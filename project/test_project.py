from project import batch_file_parse, get_user_path, open_and_parse_json, export_boundary
import pytest
from os import remove, path

json_path = '/workspaces/186669899/project/Boundary.json'
good_batchpy_path = '/workspaces/186669899/project/batch.batchpy'
bad_value_path = '/workspaces/186669899/project/test_batchv.batchpy'
no_exten_path = '/workspaces/186669899/project/batch2'
bad_extension_path = '/workspaces/186669899/project/batch2.ffs'

def test_batch_file_parse():
    assert isinstance(batch_file_parse(good_batchpy_path),tuple)
    with pytest.raises(FileNotFoundError):
        batch_file_parse(no_exten_path)
    with pytest.raises(ValueError):
        batch_file_parse(bad_value_path)

def test_get_user_path():
    assert isinstance(get_user_path(1, json_path), list)
    assert isinstance(get_user_path(1, good_batchpy_path), list)
    assert get_user_path(1, good_batchpy_path)[1] == True
    assert get_user_path(1, json_path)[1] == False
    with pytest.raises(FileNotFoundError):
        get_user_path(1, no_exten_path)
    with pytest.raises(FileNotFoundError):
        get_user_path(1, bad_extension_path)


def test_open_and_parse_json():
    assert isinstance(open_and_parse_json(json_path), list)
    assert isinstance(open_and_parse_json(json_path)[0], dict)
    with pytest.raises(FileNotFoundError):
        z, err = open_and_parse_json(no_exten_path)
        raise err

def test_export_boundary():
    parsed_data, err = open_and_parse_json(json_path)
    filename = "pytest_filename.csv"
    assert export_boundary(parsed_data, filename) == 0
    #clean up directory
    if path.exists("pytest_filename.csv"):
        remove("pytest_filename.csv")
