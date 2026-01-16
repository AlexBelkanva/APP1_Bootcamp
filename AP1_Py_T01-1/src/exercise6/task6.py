import json

file_name = input()
try:
    with open(file_name, "r") as json_file:
        file = json.load(json_file)

    if 'list1' in file and 'list2' in file:
        my_dict = file['list1'] + file['list2']
        sorted_list = sorted(my_dict, key=lambda item: item['year'])
        result = {
            "list0": sorted_list
        }
        print(json.dumps(result, indent=2))
    else:
        print("Incorrect json")

except FileNotFoundError:
    print("File does not exist")
