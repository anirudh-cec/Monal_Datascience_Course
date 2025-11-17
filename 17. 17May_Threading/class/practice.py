import threading
import os
import time

FILE_PATH = "file_changes.txt"

def get_details(old_content,new_content):
    old_lines = old_content.splitlines()
    new_lines = new_content.splitlines()

    for i,line in enumerate(new_lines):
        if i >= len(old_lines) or line != old_lines[i]:
            print(f"Line {i+1} changed or added : {line}")

    if len(old_lines) > len(new_lines):
        print("Some lines have been deleted")




def track_file_changes(file_path):
    print(f"File tracking starte for the file {file_path}")
    last_modified = os.path.getmtime(file_path)
    with open(file_path,'r') as file:
        old_content = file.read()
    
    while True:
        time.sleep(5)
        new_modified  = os.path.getmtime(file_path)
        if last_modified != new_modified:
            last_modified = new_modified
            with open(file_path,'r') as file:
                new_content = file.read()

            get_details(old_content,new_content)
            old_content = new_content

            
watcher = threading.Thread(target=track_file_changes,args=(FILE_PATH,),daemon=True)
watcher.start()

try:
    while True:
        time.sleep(5)
        print("Main Thread Is Running")
except Exception as e:
    print(f"error : {e}")