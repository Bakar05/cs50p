import sys
from PIL import Image, ImageOps

try:
    if len(sys.argv) < 3:
        sys.exit("Too few command-line arguments")
    elif len(sys.argv) > 3:
        sys.exit("Too many command-line arguments")

    input_file = sys.argv[1]
    output_file = sys.argv[2]

    valid_extensions = (".jpg", ".jpeg", ".png")

    if not input_file.endswith(valid_extensions):
        sys.exit("Invalid input or output file extension")

    elif not output_file.endswith(valid_extensions):
        sys.exit("Invalid input or output file extension")

    if input_file.split(".")[-1] != output_file.split(".")[-1]:
        sys.exit("Input and output have different extensions")

    image = Image.open(input_file)
    shirt = Image.open("shirt.png")

    size = shirt.size

    image = ImageOps.fit(image, size)

    image.paste(shirt, (0, 0), shirt)

    image.save(output_file)

except FileNotFoundError:
    sys.exit("Input does not exist")
