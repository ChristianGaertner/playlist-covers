#!/usr/bin/env python3
"""
Generate abstract brutalist, golden age computing themed monthly playlist covers.
"""

from PIL import Image, ImageDraw, ImageFont
import math
import random
from pathlib import Path
import argparse

# Theme definitions
THEMES = {
    '2025': {
        'name': '80s Neon',
        'description': 'Brutalist 80s retro computing',
        'colors': {
            'dark_bg': '#0a0a0a',      # Pure black
            'cyan': '#00ffff',         # Bright cyan
            'magenta': '#ff00ff',      # Hot magenta
            'yellow': '#ffff00',       # Bright yellow
            'white': '#ffffff',        # White
            'green': '#00ff00',        # Neon green
            'pink': '#ff1493',         # Deep pink
            'orange': '#ff8800',       # Bright orange
            'blue': '#0080ff',         # Electric blue
            'purple': '#ff00ff',       # Electric purple/magenta
            'grid_dark': '#1a1a1a',    # Dark gray for grid
        }
    },
    '2026': {
        'name': 'Pastel Paper',
        'description': 'Soft pastel print-like aesthetic',
        'colors': {
            'dark_bg': '#f5f3f0',      # Warm off-white/cream
            'cyan': '#a8d8e8',         # Soft cyan
            'magenta': '#d9a8d8',      # Soft magenta/mauve
            'yellow': '#e8d8a8',       # Soft yellow/cream
            'white': '#ffffff',        # White
            'green': '#a8d8b8',        # Soft green/sage
            'pink': '#d8a8c8',         # Soft pink
            'orange': '#d8b8a8',       # Soft orange/terracotta
            'blue': '#a8c8d8',         # Soft blue
            'purple': '#c8a8d8',       # Soft purple
            'grid_dark': '#e8e3df',    # Light gray for grid
        }
    }
}

# Default colors for legacy code
COLORS = THEMES['2025']['colors']

MONTH_NAMES = {
    1: 'JAN', 2: 'FEB', 3: 'MAR', 4: 'APR',
    5: 'MAY', 6: 'JUN', 7: 'JUL', 8: 'AUG',
    9: 'SEP', 10: 'OCT', 11: 'NOV', 12: 'DEC'
}

def add_paper_texture(img):
    """Add subtle paper-like texture using PIL filters."""
    from PIL import ImageFilter
    # Use a slight blur and contrast adjustment for paper effect
    return img.filter(ImageFilter.GaussianBlur(radius=0.5))

def draw_brutalist_grid(draw, width, height, color, step=50):
    """Draw a brutalist grid pattern."""
    for x in range(0, width, step):
        draw.line([(x, 0), (x, height)], fill=color, width=1)
    for y in range(0, height, step):
        draw.line([(0, y), (width, y)], fill=color, width=1)

def draw_geometric_shapes(draw, width, height, colors_to_use):
    """Draw abstract geometric shapes in brutalist style."""
    # Random seed for consistency per month
    shapes = []

    # Draw rectangles
    for i in range(3):
        x1 = random.randint(0, width // 2)
        y1 = random.randint(0, height // 2)
        x2 = x1 + random.randint(100, 300)
        y2 = y1 + random.randint(100, 300)
        color = random.choice(colors_to_use)
        draw.rectangle([x1, y1, x2, y2], outline=color, width=2)

def draw_scanlines(draw, width, height, color, spacing=3, opacity=0.3):
    """Draw CRT scanlines for retro computing effect."""
    # Create a semi-transparent overlay effect
    for y in range(0, height, spacing):
        draw.line([(0, y), (width, y)], fill=color, width=1)

def draw_circuit_lines(draw, width, height, color):
    """Draw circuit-like abstract lines."""
    points = [
        (50, 50),
        (width - 50, 100),
        (width - 100, height - 100),
        (100, height - 50),
        (50, 50)
    ]

    for i in range(len(points) - 1):
        draw.line(
            [points[i], points[i + 1]],
            fill=color,
            width=3
        )

def draw_dot_pattern(draw, width, height, color):
    """Draw a soft dot pattern (for pastel theme)."""
    dot_size = 70
    spacing = 180
    for x in range(0, width, spacing):
        for y in range(0, height, spacing):
            # Offset every other row for pattern
            offset = (spacing // 2) if (y // spacing) % 2 == 1 else 0
            draw.ellipse(
                [x + offset - dot_size // 2, y - dot_size // 2,
                 x + offset + dot_size // 2, y + dot_size // 2],
                outline=color, width=3
            )

def draw_wavy_lines(draw, width, height, color):
    """Draw soft wavy lines (for pastel theme)."""
    for start_y in range(0, height, 200):
        points = []
        for x in range(0, width + 50, 40):
            y = start_y + math.sin(x / 120) * 120
            points.append((x, y))
        for i in range(len(points) - 1):
            draw.line([points[i], points[i + 1]], fill=color, width=3)

def draw_bars(draw, width, height, color, direction='vertical'):
    """Draw brutalist bars."""
    if direction == 'vertical':
        bar_width = width // 12
        for i in range(0, width, bar_width * 2):
            draw.rectangle(
                [i, 0, i + bar_width, height],
                fill=color
            )
    else:
        bar_height = height // 12
        for i in range(0, height, bar_height * 2):
            draw.rectangle(
                [0, i, width, i + bar_height],
                fill=color
            )

def generate_cover(month, year, width=1000, height=1000, theme='2025'):
    """Generate a single monthly playlist cover."""
    # Seed for reproducible designs per month
    random.seed(month * 1000 + year)

    # Get theme colors
    theme_colors = THEMES[theme]['colors']

    # Create image with background
    img = Image.new('RGB', (width, height), theme_colors['dark_bg'])
    draw = ImageDraw.Draw(img)

    # Define color schemes per month for more variation - 80s neon vibes
    month_color_schemes = {
        1: {'primary': theme_colors['cyan'], 'secondary': theme_colors['magenta'], 'accent': theme_colors['pink']},
        2: {'primary': theme_colors['pink'], 'secondary': theme_colors['cyan'], 'accent': theme_colors['yellow']},
        3: {'primary': theme_colors['yellow'], 'secondary': theme_colors['green'], 'accent': theme_colors['magenta']},
        4: {'primary': theme_colors['green'], 'secondary': theme_colors['cyan'], 'accent': theme_colors['orange']},
        5: {'primary': theme_colors['magenta'], 'secondary': theme_colors['yellow'], 'accent': theme_colors['green']},
        6: {'primary': theme_colors['cyan'], 'secondary': theme_colors['pink'], 'accent': theme_colors['purple']},
        7: {'primary': theme_colors['pink'], 'secondary': theme_colors['magenta'], 'accent': theme_colors['cyan']},
        8: {'primary': theme_colors['yellow'], 'secondary': theme_colors['orange'], 'accent': theme_colors['magenta']},
        9: {'primary': theme_colors['green'], 'secondary': theme_colors['pink'], 'accent': theme_colors['blue']},
        10: {'primary': theme_colors['magenta'], 'secondary': theme_colors['green'], 'accent': theme_colors['cyan']},
        11: {'primary': theme_colors['blue'], 'secondary': theme_colors['yellow'], 'accent': theme_colors['pink']},
        12: {'primary': theme_colors['cyan'], 'secondary': theme_colors['magenta'], 'accent': theme_colors['orange']},
    }

    colors = month_color_schemes[month]

    if theme == '2025':
        # 2025: Brutalist 80s neon patterns
        # Layer 1: Brutalist grid
        draw_brutalist_grid(draw, width, height, theme_colors['grid_dark'], step=80)

        # Layer 2: Horizontal bars with primary color
        draw_bars(draw, width, height, colors['primary'], direction='horizontal')

        # Layer 3: Circuit lines with secondary color
        draw_circuit_lines(draw, width, height, colors['secondary'])

        # Layer 4: Geometric elements with all month colors
        colors_to_use = [colors['primary'], colors['secondary'], colors['accent']]
        draw_geometric_shapes(draw, width, height, colors_to_use)

        # Layer 5: Add some vertical accent lines with accent color
        for i in range(5):
            x = random.randint(0, width)
            draw.line([(x, 0), (x, height)], fill=colors['accent'], width=2)
    else:
        # 2026: Soft pastel patterns
        # Layer 1: Minimal subtle grid
        draw_brutalist_grid(draw, width, height, theme_colors['grid_dark'], step=250)

        # Layer 2: Dot pattern with primary color
        draw_dot_pattern(draw, width, height, colors['primary'])

        # Layer 3: Wavy lines with secondary color
        draw_wavy_lines(draw, width, height, colors['secondary'])

        # Layer 4: Lighter geometric elements
        colors_to_use = [colors['accent']]
        draw_geometric_shapes(draw, width, height, colors_to_use)

        # Layer 5: Few accent dots
        for i in range(3):
            x = random.randint(100, width - 100)
            y = random.randint(100, height - 100)
            draw.ellipse([x - 50, y - 50, x + 50, y + 50], outline=colors['accent'], width=3)

    # Add text: Year and Month
    try:
        # Helvetica Neue for clean, geometric 80s aesthetic
        font_size = 200
        font = ImageFont.truetype("/System/Library/Fonts/HelveticaNeue.ttc", font_size)
        small_font = ImageFont.truetype("/System/Library/Fonts/HelveticaNeue.ttc", 140)
    except:
        try:
            # Fallback to Impact
            font = ImageFont.truetype("/System/Library/Fonts/Supplemental/Impact.ttf", font_size)
            small_font = ImageFont.truetype("/System/Library/Fonts/Supplemental/Impact.ttf", 200)
        except:
            try:
                # Fallback to PT Mono which is geometric
                font = ImageFont.truetype("/System/Library/Fonts/Supplemental/PTMono.ttc", font_size)
                small_font = ImageFont.truetype("/System/Library/Fonts/Supplemental/PTMono.ttc", 200)
            except:
                font = ImageFont.load_default()
                small_font = ImageFont.load_default()

    # Draw year (smaller, positioned in bottom right area)
    year_text = str(year)
    bbox = draw.textbbox((0, 0), year_text, font=font)
    text_width = bbox[2] - bbox[0]
    text_height = bbox[3] - bbox[1]
    x = width - text_width - 60
    y = height - text_height - 100

    padding = 15
    if theme == '2026':
        # 2026: Colorful boxes, black text
        draw.rectangle(
            [x - padding, y - padding, x + text_width + padding, y + text_height + padding],
            fill=colors['primary']
        )
        draw.text((x, y), year_text, font=font, fill='#000000')
    else:
        # 2025: Black boxes, colored text
        draw.rectangle(
            [x - padding, y - padding, x + text_width + padding, y + text_height + padding],
            fill='#000000'
        )
        draw.text((x, y), year_text, font=font, fill=colors['primary'])

    # Draw month (smaller, positioned in bottom left area)
    month_text = MONTH_NAMES[month]
    bbox = draw.textbbox((0, 0), month_text, font=small_font)
    text_width = bbox[2] - bbox[0]
    text_height = bbox[3] - bbox[1]
    x = 60
    y = height - text_height - 100

    if theme == '2026':
        # 2026: Colorful boxes, black text
        draw.rectangle(
            [x - padding, y - padding, x + text_width + padding, y + text_height + padding],
            fill=colors['secondary']
        )
        draw.text((x, y), month_text, font=small_font, fill='#000000')
    else:
        # 2025: Black boxes, colored text
        draw.rectangle(
            [x - padding, y - padding, x + text_width + padding, y + text_height + padding],
            fill='#000000'
        )
        draw.text((x, y), month_text, font=small_font, fill=colors['secondary'])

    # Apply paper texture for print-like aesthetic on 2026 theme
    if theme == '2026':
        img = add_paper_texture(img)

    return img

def main():
    """Generate covers for all 12 months."""
    parser = argparse.ArgumentParser(
        description='Generate abstract brutalist playlist covers'
    )
    parser.add_argument(
        '--year',
        type=int,
        default=2025,
        help='Year to generate covers for (default: 2025)'
    )
    parser.add_argument(
        '--theme',
        choices=list(THEMES.keys()),
        default='2025',
        help='Theme to use: 2025 (80s Neon), 2026 (Pastel Paper)'
    )

    args = parser.parse_args()

    output_dir = Path('covers')
    output_dir.mkdir(exist_ok=True)

    theme_name = THEMES[args.theme]['name']
    print(f"Generating 12 monthly playlist covers for {args.year}...")
    print(f"Theme: {theme_name} ({THEMES[args.theme]['description']})")
    print()

    for month in range(1, 13):
        img = generate_cover(month, args.year, theme=args.theme)
        filename = output_dir / f"{args.year}_{month:02d}_{MONTH_NAMES[month]}.png"
        # Save with compression
        img.save(filename, 'PNG', optimize=True)
        print(f"✓ Generated: {filename}")

    print(f"\nAll covers saved to '{output_dir}' directory!")

if __name__ == '__main__':
    main()
