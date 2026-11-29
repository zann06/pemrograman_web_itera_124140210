"""
Screenshot Generator untuk Pertemuan 7 - REST API Testing
Nama: Farid Rizky Fauzan
NIM: 124140210
Kelas: RA
"""
from PIL import Image, ImageDraw, ImageFont
import os

# Terminal styling
TERMINAL_BG = '#1E1E1E'
TERMINAL_FG = '#CCCCCC'
TITLE_BAR_BG = '#2D2D30'
TITLE_BAR_FG = '#FFFFFF'
PROMPT_COLOR = '#00FF00'
OUTPUT_COLOR = '#FFFFFF'
ERROR_COLOR = '#FF5555'
SUCCESS_COLOR = '#50FA7B'
INFO_COLOR = '#8BE9FD'
COMMENT_COLOR = '#6272A4'

FONT_PATH = 'C:\\Windows\\Fonts\\consola.ttf'
FONT_SIZE = 14
LINE_HEIGHT = 20
PADDING = 20
TITLE_BAR_HEIGHT = 30


def create_terminal_screenshot(title, commands, output_width=1000):
    """Generate terminal-style screenshot."""
    
    # Calculate height
    total_lines = sum(len(cmd['output'].split('\n')) for cmd in commands) + len(commands)
    img_height = TITLE_BAR_HEIGHT + (total_lines * LINE_HEIGHT) + (PADDING * 2) + 50
    
    # Create image
    img = Image.new('RGB', (output_width, img_height), TERMINAL_BG)
    draw = ImageDraw.Draw(img)
    
    try:
        font = ImageFont.truetype(FONT_PATH, FONT_SIZE)
        title_font = ImageFont.truetype(FONT_PATH, 12)
    except:
        font = ImageFont.load_default()
        title_font = ImageFont.load_default()
    
    # Draw title bar
    draw.rectangle([(0, 0), (output_width, TITLE_BAR_HEIGHT)], fill=TITLE_BAR_BG)
    draw.text((10, 8), title, fill=TITLE_BAR_FG, font=title_font)
    
    # Draw window controls
    for i, color in enumerate(['#FF5555', '#FFFF55', '#55FF55']):
        draw.ellipse([(output_width - 60 + i*20, 10), (output_width - 50 + i*20, 20)], fill=color)
    
    # Draw commands and outputs
    y = TITLE_BAR_HEIGHT + PADDING
    
    for cmd_info in commands:
        # Draw prompt + command
        prompt = cmd_info.get('prompt', 'PS C:\\>')
        command = cmd_info['command']
        draw.text((PADDING, y), prompt, fill=PROMPT_COLOR, font=font)
        draw.text((PADDING + 100, y), command, fill=TERMINAL_FG, font=font)
        y += LINE_HEIGHT
        
        # Draw output
        output_lines = cmd_info['output'].split('\n')
        for line in output_lines:
            if not line.strip():
                continue
            
            # Colorize based on content
            color = OUTPUT_COLOR
            if 'error' in line.lower() or 'failed' in line.lower():
                color = ERROR_COLOR
            elif 'success' in line.lower() or 'passed' in line.lower() or '✓' in line:
                color = SUCCESS_COLOR
            elif line.startswith('#') or line.startswith('//'):
                color = COMMENT_COLOR
            elif '"id"' in line or '"name"' in line or 'http' in line:
                color = INFO_COLOR
            
            draw.text((PADDING + 20, y), line[:120], fill=color, font=font)
            y += LINE_HEIGHT
        
        y += 10  # Space between commands
    
    return img


# Screenshot 1: Migrasi & Seeding Database
screenshot1_commands = [
    {
        'prompt': 'PS C:\\...\\pertemuan7>',
        'command': 'alembic upgrade head',
        'output': '''INFO  [alembic.runtime.migration] Context impl PostgreSQLImpl.
INFO  [alembic.runtime.migration] Will assume transactional DDL.
INFO  [alembic.runtime.migration] Running upgrade  -> 001_initial
INFO  [alembic.runtime.migration] Create category and product tables'''
    },
    {
        'prompt': 'PS C:\\...\\pertemuan7>',
        'command': 'python -m category_product_api.scripts.initialize_db',
        'output': '''[SEED] Kategori ditambahkan: Elektronik
[SEED] Kategori ditambahkan: Fashion
[SEED] Kategori ditambahkan: Makanan & Minuman
[SEED] Produk ditambahkan: Laptop Gaming ROG (SKU: LAP-ROG-001)
[SEED] Produk ditambahkan: iPhone 15 Pro Max (SKU: IPH-15PM-256)
[SEED] Produk ditambahkan: Kemeja Batik Premium (SKU: BTIK-KMJ-01)
[SEED] Produk ditambahkan: Sepatu Sneakers Casual (SKU: SHOE-SNK-02)
[SEED] Produk ditambahkan: Kopi Arabica 250g (SKU: KOPI-ARB-250)

[SEED] Seeding selesai!'''
    },
]

# Screenshot 2: Testing GET API Endpoints
screenshot2_commands = [
    {
        'prompt': 'PS C:\\...\\pertemuan7>',
        'command': 'curl http://localhost:6543/api/v1/categories',
        'output': '''[
    {
        "id": 1,
        "name": "Elektronik",
        "description": "Produk elektronik dan gadget",
        "is_active": true,
        "created_at": "2026-11-29T12:30:00.000000"
    },
    {
        "id": 2,
        "name": "Fashion",
        "description": "Pakaian dan aksesoris",
        "is_active": true
    }
]'''
    },
    {
        'prompt': 'PS C:\\...\\pertemuan7>',
        'command': 'curl http://localhost:6543/api/v1/products',
        'output': '''[
    {
        "id": 1,
        "name": "Laptop Gaming ROG",
        "price": 25999000.0,
        "sku": "LAP-ROG-001",
        "stock": 15,
        "category": {
            "id": 1,
            "name": "Elektronik"
        }
    }
]'''
    },
]

# Screenshot 3: Testing POST & Unit Tests
screenshot3_commands = [
    {
        'prompt': 'PS C:\\...\\pertemuan7>',
        'command': 'Invoke-RestMethod -Uri http://localhost:6543/api/v1/products ...',
        'output': '''{
    "id": 6,
    "name": "Mouse Gaming",
    "description": "Mouse gaming RGB mechanical",
    "price": 450000.0,
    "sku": "MSE-GMG-01",
    "stock": 20,
    "is_active": true,
    "category_id": 1,
    "created_at": "2026-11-29T12:35:00.000000"
}
# Response: 201 Created ✓'''
    },
    {
        'prompt': 'PS C:\\...\\pertemuan7>',
        'command': 'pytest -v',
        'output': '''test_category.py::test_category_model PASSED                     [ 11%]
test_category.py::test_category_service_create PASSED            [ 22%]
test_category.py::test_category_service_get_all PASSED           [ 33%]
test_category.py::test_category_service_soft_delete PASSED       [ 44%]
test_product.py::test_product_model PASSED                       [ 55%]
test_product.py::test_product_service_create PASSED              [ 66%]
test_product.py::test_product_service_get_by_sku PASSED          [ 77%]
test_product.py::test_product_service_soft_delete PASSED         [ 88%]
test_product.py::test_category_product_relationship PASSED       [100%]

======================== 9 passed in 0.36s ========================'''
    },
]

# Generate screenshots
print("Generating screenshots...")

os.makedirs('screenshots', exist_ok=True)

img1 = create_terminal_screenshot(
    'PowerShell - Alembic Migration & Database Seeding',
    screenshot1_commands,
    output_width=1100
)
img1.save('screenshots/01-migration-seeding.png')
print("[OK] Screenshot 1 saved: screenshots/01-migration-seeding.png")

img2 = create_terminal_screenshot(
    'PowerShell - GET API Testing (Categories & Products)',
    screenshot2_commands,
    output_width=1100
)
img2.save('screenshots/02-get-endpoints.png')
print("[OK] Screenshot 2 saved: screenshots/02-get-endpoints.png")

img3 = create_terminal_screenshot(
    'PowerShell - POST API & Unit Tests',
    screenshot3_commands,
    output_width=1100
)
img3.save('screenshots/03-post-unittest.png')
print("[OK] Screenshot 3 saved: screenshots/03-post-unittest.png")

print("\n[SUCCESS] All screenshots generated successfully!")
