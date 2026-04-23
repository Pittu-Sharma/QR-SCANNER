import qrcode
from PIL import Image, ImageDraw, ImageFont

def generate_stylish_qr(url, logo_path, output_name, text, color):

    qr = qrcode.QRCode(
        error_correction=qrcode.constants.ERROR_CORRECT_H,
        box_size=10,
        border=4,
    )

    qr.add_data(url)
    qr.make(fit=True)

    img = qr.make_image(fill_color=color, back_color="white").convert('RGB')

    # We are adding logo here 

    logo = Image.open(logo_path)

    qr_width, qr_height = img.size
    logo_size = qr_width // 4

    logo = logo.resize((logo_size, logo_size))

    pos = ((qr_width - logo_size) // 2, (qr_height - logo_size) // 2)

    img.paste(logo, pos, mask=logo if logo.mode == 'RGBA' else None)

    # we are adding space for text in qr code 
    new_height = qr_height + 50
    final_img = Image.new("RGB", (qr_width, new_height), "white")
    final_img.paste(img, (0, 0))

    draw = ImageDraw.Draw(final_img)

    try:
        font = ImageFont.truetype("arial.ttf", 18)
    except:
        font = ImageFont.load_default()

    text_width = draw.textlength(text, font=font)
    text_position = ((qr_width - text_width) // 2, qr_height + 10)

    draw.text(text_position, text, fill="black", font=font)

    final_img.save(output_name)
    print(f"{output_name} created ✅")


# These are the calls function for each platform 

generate_stylish_qr(
    "https://github.com/Pittu-Sharma",
    "logos/github.png",
    "github_qr.png",
    "Scan for GitHub",
    "black"
)

generate_stylish_qr(
    "https://leetcode.com/u/Pittu-Sharma/",
    "logos/leetcode.png",
    "leetcode_qr.png",
    "Scan for LeetCode",
    "orange"
)

generate_stylish_qr(
    "https://www.codechef.com/users/pittup25",
    "logos/codechef.png",
    "codechef_qr.png",
    "Scan for CodeChef",
    "brown"
)

generate_stylish_qr(
    "https://www.linkedin.com/in/pittu-sharma-0a7a84366/",
    "logos/linkedin.png",
    "linkedin_qr.png",
    "Scan for LinkedIn",
    "Blue"
)