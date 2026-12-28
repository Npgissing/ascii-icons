# ascii-icons

An attempt to turn windows icons into ascii art. Windows 11
Because windows icons are so small, it doesn't work as well as I wanted

# usage

1. Using the terminal, navigate to the location you would like the program and run
   `git clone https://github.com/Npgissing/ascii-icons`

2. Right click on the windows app on the desktop and click `Properties`. For shortcuts (app icons), navigate to `Change Icon` and copy the path for the icon file. Sometimes the file will be embedded in the exe, however there is usually and ico somewhere in the program files. For windows icons, like folders, navigate to `Customize` and then `Change Icon` and look for the image file there to use.
3. Once you have the path to the image file, run from the original project folder:
   ```
   python ascii_spin.py [options]
   ------------------------------
   options:
   -f, --file [file path]
   -o, --output [output path]
   -s, --size [output size]
   ```
   If there is no input file is provided, a file explorer window will be pulled up to find one.
   If no output file is provided, the default is the output folder in the project folder.
4. Finally, navigate back to the customization option menu and use the file explorer to select the new ico file.
