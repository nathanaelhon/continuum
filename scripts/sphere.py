from PIL import Image
import math

# Canvas dimensions
size = 64
radius = 29
center = (size - 1) / 2

# Create transparent canvas
image = Image.new("RGBA", (size, size), (0, 0, 0, 0))

# Examine every pixel
for y in range(size):
    for x in range(size):

        # Calculate position relative to center
        dx = (x - center) / radius
        dy = (y - center) / radius

        # Calculate squared distance
        distance = dx**2 + dy**2

        # Ignore pixels outside the sphere
        if distance > 1:
            continue

        # Calculate depth
        dz = math.sqrt(1 - distance)

        # Simulate sunlight from the upper left
        light = -0.5 * dx - 0.5 * dy + 0.7 * dz

        # Prevent completely black shadows
        brightness = max(0.15, min(1, light))

        # Calculate ocean color
        red = int(30 * brightness)
        green = int(120 * brightness)
        blue = int(255 * brightness)

        # Draw the pixel
        image.putpixel(
            (x, y),
            (red, green, blue, 255)
        )

# Save our sphere
image.save("docs/images/earth.png")

print("Sphere rendered successfully!")
