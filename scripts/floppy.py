from PIL import Image, ImageDraw

# Create a transparent 32 x 32 pixel canvas
image = Image.new("RGBA", (32, 32), (0, 0, 0, 0))

draw = ImageDraw.Draw(image)

# Define our color palette
black = "#000000"
blue = "#000080"
light_blue = "#4040ff"
silver = "#c0c0c0"
white = "#ffffff"
gray = "#808080"
red = "#800000"

# Outer casing
draw.polygon([
    (2, 1),
    (25, 1),
    (29, 5),
    (29, 30),
    (2, 30)
], fill=blue, outline=black)

# Highlight along the casing
draw.line((3, 2, 24, 2), fill=light_blue)
draw.line((3, 2, 3, 29), fill=light_blue)

# Metal shutter
draw.rectangle((8, 1, 23, 12),
               fill=silver, outline=black)

# Shutter opening
draw.rectangle((17, 3, 20, 10),
               fill=black)

# Shutter highlight
draw.line((9, 2, 9, 11), fill=white)

# Paper label
draw.rectangle((6, 16, 25, 29),
               fill=white, outline=black)

# Red label stripe
draw.rectangle((7, 17, 24, 19),
               fill=red)

# Handwriting lines
for y in (22, 25, 27):
    draw.line((9, y, 22, y), fill=gray)

# Write protection hole
draw.rectangle((26, 25, 27, 27),
               fill=black)

# Save the finished image
image.save("docs/images/floppy.png")

print("Floppy disk created successfully!")
