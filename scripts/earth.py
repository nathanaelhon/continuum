from PIL import Image, ImageEnhance
import math

# Load Earth's geographical texture
texture = Image.open("assets/textures/earth.jpg").convert("RGB")

# Enhance colors for our vintage display
texture = ImageEnhance.Color(texture).enhance(1.6)
texture = ImageEnhance.Brightness(texture).enhance(1.4)

tex_width, tex_height = texture.size

# Canvas dimensions
size = 64
radius = 29
center = (size - 1) / 2

# Center the Americas in our view
rotation = -90

# Create transparent canvas
image = Image.new("RGBA", (size, size), (0, 0, 0, 0))

# Render every pixel
for y in range(size):
    for x in range(size):

        dx = (x - center) / radius
        dy = (y - center) / radius

        distance = dx**2 + dy**2

        if distance > 1:
            continue

        # Calculate spherical depth
        dz = math.sqrt(1 - distance)

        # Calculate geographical coordinates
        latitude = math.degrees(math.asin(-dy))
        longitude = math.degrees(math.atan2(dx, dz))

        # Apply planetary rotation
        longitude += rotation

        # Convert coordinates into texture positions
        u = ((longitude + 180) / 360) % 1
        v = (90 - latitude) / 180

        tx = int(u * tex_width)
        ty = min(int(v * tex_height), tex_height - 1)

        # Retrieve actual geographical colors
        red, green, blue = texture.getpixel((tx, ty))

        # Simulate sunlight
        light = -0.5 * dx - 0.5 * dy + 0.7 * dz
        brightness = max(0.25, min(1.0, light))

        # Apply illumination
        red = int(red * brightness)
        green = int(green * brightness)
        blue = int(blue * brightness)

        # Draw the finished pixel
        image.putpixel(
            (x, y),
            (red, green, blue, 255)
        )

# Save the rendered planet
image.save("docs/images/earth.png")

print("Planet Earth rendered successfully!")
