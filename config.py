import cloudinary

# --------------------------------------
# Cloudinary Configuration
# --------------------------------------
CLOUDINARY_CONFIG = {
    "cloud_name": "dbgjdcdlt",
    "api_key": "941762488275477",
    "api_secret": "LuAKU4XZnBZyC3Q8UPK041J-V7M"
}


def init_cloudinary():
   
    cloudinary.config(**CLOUDINARY_CONFIG)
