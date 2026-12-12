import os

file_path  =os.path.join(os.path.dirname(__file__), "pre_script_output.txt")

with open(file_path, "w") as f:
    f.write("Pre script executed successfully.\n")