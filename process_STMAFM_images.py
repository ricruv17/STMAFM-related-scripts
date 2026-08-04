"""
Usage:
    0. Preprocess: generate .svg images by exporting them from Createc's STMAFM program.
    This specific format is preferred because the images will contain all of the imaging parameters.

    1. Make a folder where you will process the images.
        1.1. Copy those .svg images to said folder.
        1.2. Copy the .dat images you used to generate the .svg images to the folder.
        1.3. Copy this file to the folder.
    
    2. Open your MobaXterm terminal in that folder. To do that, you can either:
        2.1. Right click on the directory and click on "Open MobaXterm terminal here"
        2.2. Alternatively, you can use "cd destination_directory" to change directory and "ls" to see the files in your current directory.
        2.3. If you made a mistake and want to go to the previous directory, enter "cd .."

    3. Run this script to process the files. Here are some options you can copy and paste:
        3.1. Process one file:
             python3 process_images.py filename.svg
        3.2. Process three files:
             python3 process_images.py filename1.svg filename2.svg filename3.svg
        3.3. Process all .svg files in the directory:
             python3 process_images.py *.svg
            
    4. The program will output a .png version of each processed file, which can be easily pasted into a Powerpoint presentation.

    Pro tip: you can press "Tab" to auto-complete the names of the files or directories in MobaXterm.
"""

import subprocess
import sys
import os

# Set your Inkscape program path (adjust if needed)
program_location = '/mnt/c/Program Files/Inkscape/bin/inkscape.exe'

def has_filename_tag(lines, filename):
    search_tag = f'<text x="0" y="150" fill="black" style="font-size:4.0px" >Filename: {filename}</text>'
    return any(search_tag in line for line in lines)

def fit_all_into_frame(list_of_files):
    for filename in list_of_files:
        with open(filename, 'r', encoding='latin1') as file:
            filedata = file.read()

        filedata = filedata.replace('y="-5"', 'y="-2"')

        with open(filename, 'w') as file:
            file.write(filedata)


def find_imagesize(filename):
    with open(filename, 'r', encoding='latin1') as f:
        for line in f:
            if 'Length x' in line:
                x_size = float(line.split('=')[-1])
            elif 'Length y' in line:
                y_size = float(line.split('=')[-1])
    return x_size, y_size


def edit_filename(list_of_files):
    for filename in list_of_files:
        with open(filename, "r", encoding='latin1') as file:
            lines = file.readlines()

        # Skip modification if filename tag already exists
        if has_filename_tag(lines, filename):
            print(f"[INFO] Skipping filename edit for {filename} (already tagged).")
            continue

        with open(filename, "w") as file:
            lines.pop(1)  # remove unformatted filename line
            lines.pop(-1)  # remove closing </svg> to allow insertion
            lines.pop(-1)  # remove line with unformatted Imagesize X
            for line in lines:
                if 'Angstroem' in line:
                    line = line.replace('Angstroem', 'Å')
                file.write(line)

            x_size, y_size = find_imagesize(filename[:18])
            x_size_line = f'<text x="0" y="140" fill="black" style="font-size:4.0px" >Imagesize X: {x_size} Å </text>'
            y_size_line = f'<text x="0" y="145" fill="black" style="font-size:4.0px" >Imagesize Y: {y_size} Å </text>'
            name_line = f'<text x="0" y="150" fill="black" style="font-size:4.0px" >Filename: {filename}</text>'

            file.write(x_size_line)
            file.write(y_size_line)
            file.write(name_line)
            file.write('\n</svg>')

def export_to_png(list_of_files):
    for filename in list_of_files:
        base = os.path.splitext(filename)[0]
        render_images_commands = [
            program_location,
            filename,
            '--actions=select-all;transform-scale:0.9;transform-translate:0,5;fit-canvas-to-selection',
            '--export-type=png',
            '--export-dpi=450',
            f'--export-filename={base}.png'
        ]
        subprocess.run(render_images_commands)

# --- Entry Point ---
arguments = sys.argv[1:]

fit_all_into_frame(arguments)
edit_filename(arguments)
export_to_png(arguments)
