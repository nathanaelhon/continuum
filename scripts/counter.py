from PIL import Image, ImageDraw, ImageFont

# Counter configuration
number = "001995"
digit_width = 20
height = 30
width = len(number) * digit_width + 8

# Create canvas
image = Image.new("RGB", (width, height), "#808080")
draw = ImageDraw.Draw(image)

# Outer beveled frame
draw.rectangle((0, 0, width-1, height-1), fill="#404040")
draw.line((0, 0, width-1, 0), fill="#ffffff")
draw.line((0, 0, 0, height-1), fill="#ffffff")
draw.line((0, height-1, width-1, height-1), fill="#000000")
draw.line((width-1, 0, width-1, height-1), fill="#000000")

# Load a monospaced font
font = ImageFont.truetype("DejaVuSansMono-Bold.ttf", 20)

# Draw individual digit compartments
for i, digit in enumerate(number):

    x = 4 + i * digit_width

    # Black background
    draw.rectangle(
        (x, 3, x + 18, 26),
        fill="#001000"
    )

    # Mechanical shading
    draw.rectangle(
        (x, 4, x + 18, 14),
        fill="#002000"
    )

    # Illuminated digit
    draw.text(
        (x + 9, 15),
        digit,
        font=font,
        fill="#00ff00",
        anchor="mm"
    )

    # Mechanical divider
    draw.line(
        (x, 15, x + 18, 15),
        fill="#004000"
    )

# Save the counter
image.save("docs/images/counter.png")

print("Visitor counter created successfully!")
