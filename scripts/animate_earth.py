from PIL import Image, ImageEnhance
import math

# Load Earth's texture
texture = Image.open("assets/textures/earth.jpg").convert("RGB")

# Enhance geographical features
texture = ImageEnhance.Color(texture).enhance(1.8)
texture = ImageEnhance.Brightness(texture).enhance(1.6)

tex_width, tex_height = texture.size

# Rendering configuration
size = 64
radius = 29
center = (size - 1) / 2

# Animation configuration
frame_count = 72
frames = []

# Render individual frames
for frame in range(frame_count):

    rotation = -90 - (frame * 360 / frame_count)

    image = Image.new("RGBA", (size, size), (0, 0, 0, 0))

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

            # Rotate Earth's surface
            longitude += rotation

            # Texture mapping
            u = ((longitude + 180) / 360) % 1
            v = (90 - latitude) / 180

            tx = int(u * tex_width)
            ty = min(int(v * tex_height), tex_height - 1)

            red, green, blue = texture.getpixel((tx, ty))

            # Simulate sunlight and ambient illumination
            light = -0.5 * dx - 0.5 * dy + 0.7 * dz
            brightness = 0.45 + 0.55 * max(0, light)

            red = int(red * brightness)
            green = int(green * brightness)
            blue = int(blue * brightness)

            # Atmospheric rim
            atmosphere = (1 - dz)**3

            red = min(255, int(red + 30 * atmosphere))
            green = min(255, int(green + 90 * atmosphere))
            blue = min(255, int(blue + 160 * atmosphere))

            image.putpixel(
                (x, y),
                (red, green, blue, 255)
            )

    # Convert to a GIF-compatible color palette
    palette = image.convert("RGB").quantize(colors=255)
    alpha = image.getchannel("A")

    # Reserve color 255 for transparency
    palette.paste(255, mask=alpha.point(lambda a: 255 if a == 0 else 0))

    frames.append(palette)

    print(f"Rendered frame {frame + 1} of {frame_count}")

# Encode animated GIF
frames[0].save(
    "docs/images/earth.gif",
    save_all=True,
    append_images=frames[1:],
    duration=100,
    loop=0,
    transparency=255,
    disposal=2,
    optimize=False
)

print("Animated Earth created successfully!")
