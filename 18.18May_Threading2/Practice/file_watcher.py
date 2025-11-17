import threading
import os
import time

def get_details(old_content,new_content):
    old_lines = old_content.splitlines()
    new_lines = new_content.splitlines()

    for i,line in enumerate(new_lines):
        if i>len(old_lines) or line != old_lines[i]:
            print(f"Line {i+1} changed or added : {line}")
        if len(old_lines) > len(new_lines):
            print("Some data has been deleted")



def file_compare(file_path):
    print(f"File comparision started for the file {file_path}")
    last_modified = os.path.getmtime(file_path)

    with open(file_path,'r') as file:
        old_content = file.read()

    while True:
        try:
            time.sleep(5)
            current_modified = os.path.getmtime(file_path)
            if current_modified != last_modified:
                last_modified = current_modified
                with open(file_path,'r') as file:
                    new_content = file.read()

                get_details(old_content,new_content)
                old_content = new_content

        except Exception as e:
            print(f"Error :{e}")