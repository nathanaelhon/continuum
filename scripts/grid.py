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

        # Convert coordinates to latitude and longitude
        latitude = math.degrees(math.asin(-dy))
        longitude = math.degrees(math.atan2(dx, dz))
 
        # Simulate sunlight from the upper left
        light = -0.5 * dx - 0.5 * dy + 0.7 * dz

        # Prevent completely black shadows
        brightness = max(0.15, min(1, light))

        # Calculate ocean color
        red = int(30 * brightness)
        green = int(120 * brightness)
        blue = int(255 * brightness)

        # Draw geographical grid every 15 degrees
        if (abs(latitude - round(latitude / 15) * 15) < 1.2 or
            abs(longitude - round(longitude / 15) * 15) < 1.2):

            red = int(150 * brightness)
            green = int(220 * brightness)
            blue = int(255 * brightness)

        # Highlight the equator
        if abs(latitude) < 1.2:
            red = 255
            green = 220
            blue = 0

        # Highlight the prime meridian
        if abs(longitude) < 1.2:
            red = 255
            green = 80
            blue = 80

        # Draw the pixel
        image.putpixel(
            (x, y),
            (red, green, blue, 255)
        )

# Save our sphere
image.save("docs/images/earth.png")

print("Sphere rendered successfully!")
