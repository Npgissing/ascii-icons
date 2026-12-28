import argparse, re, math, tkinter as tk
from PIL import Image, ImageFont, ImageDraw
from tkinter import filedialog
from pathlib import Path

BRIGHTNESS = ".:-+od%@"
EDGES = "()"


def generate_ascii_icon(file, output, size, font):
    # Open the input image file
    with Image.open(file) as img:
        # Ensure the image is in RGBA mode for proper alpha channel handling
        if img.mode != "RGBA":
            img = img.convert("RGBA")
        # Resize the image to 128 pixels wide for icon generation
        W, H = math.floor(int(size) / font.size), math.floor(int(size) / font.size)
        resized = img.resize((W, H), resample=Image.Resampling.MKS2021)
        PIXELS = resized.load()
        for y in range(H):
            for x in range(W):
                r, g, b, a = PIXELS[x, y]
                escape_code = f"\033[38;2;{r};{g};{b}m"
                print(f"{escape_code}0\033[0m", end="") if a > 0 else print(" ", end="")
            print()

    img = Image.new("RGBA", (int(size), int(size)))
    draw = ImageDraw.Draw(img)
    for y in range(H):
        for x in range(W):
            r, g, b, a = PIXELS[x, y]
            draw.text(
                (x * font.size, y * font.size),
                BRIGHTNESS[a * (len(BRIGHTNESS) - 1) // 256],
                fill=(r, g, b, 255),
                font=font,
            )
    img.save(output, format="ICO")


def main():
    parser = argparse.ArgumentParser(description="ASCII Icons Generator", usage="python ascii_icons.py [options]")
    parser.add_argument("-f", "--file", nargs="?", help="name of the input image file")
    parser.add_argument("-o", "--output", nargs="?", help="name of the output image file")
    parser.add_argument("-s", "--size", default=128, help="size of the output icon")
    args = parser.parse_args()

    # If no input file, use a file explorer to select one
    if not args.file:
        root = tk.Tk()
        root.withdraw()  # Hide the root window
        FILE = filedialog.askopenfilename(title="Select input image file")
    else:
        FILE = args.file

    # If no output file, generate one based on input file and place in output directory
    if not args.output:
        # Matching file name and extension
        match = re.match(r"(.*\\)?(.+)\.(.+)$", FILE)
        if match:
            # Create the output path with the name of the input file
            OUTPUT = Path.cwd() / "output" / (match.group(2) + ".ico")
            # Check if the output file already exists and report that it overwrites the existing file
            if OUTPUT.is_file() and input(f"File {OUTPUT} already exists. Overwrite? (y/n): ").lower() != "y":
                print("Cancelling generation")
                return
        else:  # Default to a generic output file name
            OUTPUT = Path.cwd() / "output" / "output.ico"
    else:  # Make sure the output file is a .ico file, if not, append the .ico extension
        OUTPUT = args.output if re.search(r"\.ico$", args.output) else Path.cwd() / "output" / (args.output + ".ico")
    print(f"FILE: {FILE}, OUTPUT: {OUTPUT}, size: {args.size}")

    FONT_SIZE = args.size // 10
    print(f"FONT_SIZE: {FONT_SIZE}")
    FONT = ImageFont.truetype("C:/Windows/Fonts/consola.ttf", FONT_SIZE)

    # Generate the ASCII icon from the input file
    try:
        generate_ascii_icon(FILE, OUTPUT, args.size, FONT)
    except Exception as e:
        print(f"Error generating ASCII icon: {e}")


if __name__ == "__main__":
    main()
