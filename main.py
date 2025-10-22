import sys
import asyncio


if sys.platform.startswith("win"):
    asyncio.set_event_loop_policy(asyncio.WindowsProactorEventLoopPolicy())

import os
import tempfile
from contextlib import asynccontextmanager
from fastapi import FastAPI
import uvicorn
from jinja2 import Environment, DictLoader
import cloudinary
import cloudinary.uploader
from concurrent.futures import ThreadPoolExecutor
from playwright.async_api import async_playwright
from pydantic import BaseModel
from typing import List, Dict, Any


from templates.template_1 import TEMPLATE_1
from templates.template_2 import TEMPLATE_2
from templates.template_3 import TEMPLATE_3
from templates.template_4 import TEMPLATE_4
from templates.template_5 import TEMPLATE_5
from templates.template_6 import TEMPLATE_6
from templates.template_7 import TEMPLATE_7
from templates.template_8 import TEMPLATE_8
from templates.template_9 import TEMPLATE_9
from templates.template_10 import TEMPLATE_10
from templates.template_11 import TEMPLATE_11
from templates.template_12 import TEMPLATE_12
from templates.template_13 import TEMPLATE_13
from templates.template_14 import TEMPLATE_14
from templates.template_15 import TEMPLATE_15
from templates.template_16 import TEMPLATE_16
from templates.template_17 import TEMPLATE_17
from templates.template_18 import TEMPLATE_18


from config import init_cloudinary

# -----------------------
# Cloudinary Config
# -----------------------
init_cloudinary()

# -----------------------
# Thread pool for blocking operations
# -----------------------
executor = ThreadPoolExecutor(max_workers=3)


MASTER_TEMPLATES = {
    "template_1": TEMPLATE_1,
    "template_2": TEMPLATE_2,
    "template_3": TEMPLATE_3,
    "template_4": TEMPLATE_4,
    "template_5": TEMPLATE_5,
    "template_6": TEMPLATE_6,
    "template_7": TEMPLATE_7,
    "template_8": TEMPLATE_8,
    "template_9": TEMPLATE_9,
    "template_10": TEMPLATE_10,
    "template_11": TEMPLATE_11,
    "template_12": TEMPLATE_12,
    "template_13": TEMPLATE_13,
    "template_14": TEMPLATE_14,
    "template_15": TEMPLATE_15,
    "template_16": TEMPLATE_16,
    "template_17": TEMPLATE_17,
    "template_18": TEMPLATE_18,
}


# -----------------------
# HTML to Image using Playwright
# -----------------------
async def html_to_image(html_content: str, output_path: str):
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        try:
            page = await browser.new_page(viewport={"width": 1275, "height": 1650})
            await page.set_content(html_content, wait_until="networkidle")
            await page.screenshot(path=output_path, clip={"x": 0, "y": 0, "width": 1275, "height": 1650})

        finally:
            await browser.close()
    return output_path


# -----------------------
# Upload to Cloudinary
# -----------------------
def upload_to_cloudinary(file_path: str):
    result = cloudinary.uploader.upload(
        file_path,
        folder="RealEstateFlyers",
        transformation=[
            {
                "width": 1275,
                "height": 1650,
                "crop": "scale" 
            }
        ]
    )
    return result["secure_url"]



# -----------------------
# Template Rendering
# -----------------------
def render_template(template_name: str, payload: dict) -> str:
    env = Environment(loader=DictLoader(MASTER_TEMPLATES))
    template = env.get_template(template_name)
    return template.render(**payload)


# -----------------------
# Processing Function
# -----------------------
async def process_template(item):
    try:
        html_content = render_template(item["template_key"], item["payload"])

        with tempfile.NamedTemporaryFile(suffix=".png", delete=False) as tmp:
            image_path = tmp.name

        await html_to_image(html_content, image_path)

        loop = asyncio.get_event_loop()
        cloudinary_url = await loop.run_in_executor(executor, upload_to_cloudinary, image_path)

        # Cleanup
        if os.path.exists(image_path):
            os.remove(image_path)

        return {
            "status": "success",
            "template_id": item["template_id"],
            "image_url": cloudinary_url
        }

    except Exception as e:
        return {
            "status": "error",
            "template_id": item["template_id"],
            "error": str(e)
        }


# -----------------------
# Lifespan Manager
# -----------------------
@asynccontextmanager
async def lifespan(app: FastAPI):
    print("Application starting... Ready!")
    yield
    executor.shutdown(wait=True)
    print("Application shutting down.....")


app = FastAPI(lifespan=lifespan)


# -----------------------
# API Models
# -----------------------
class GenerateRequest(BaseModel):
    templates: List[str]
    form_data: Dict[str, Any]



TEMPLATE_ID_MAP = {
    "k4qoBVDygmajZzN0gj": "template_1",
    "6anBGWDAOXWEZO3812": "template_2",
    "0MkzgpZ4PozBZyVrml": "template_3",
    "E9YaWrZMxlVabnRd74": "template_4",
    "A37YJe5qL3NlZmpvWK": "template_5",
    "8BK3vWZJP8G1DJzk1a": "template_6",
    "97xPQmDnpaL4ZG3E82": "template_7",
    "6jq8BX57xX8XDnlwWa": "template_8",
    "N1qMxz5v6yQm5eQ4ko": "template_9",
    "k4qoBVDygmQWZzN0gj": "template_10",
    "3g8zka5YkyLjbEJXBY": "template_11",
    "97xPQmDnpa74ZG3E82": "template_12",
    "6jq8BX57xXRYDnlwWa": "template_13",
    "qY4mReZpXwprZ97lP8": "template_14",
    "7wpnPQZzKE1y5dOgxo": "template_15",
    "RnxGpW5lvM8ybEXrJ1": "template_16",
    "Kp21rAZjYlOGb6eLnd": "template_17",
    "A37YJe5qL3n0ZmpvWK": "template_18"
}


@app.post("/generate")
async def generate_templates(body: GenerateRequest):
    templates = body.templates
    payload = body.form_data


    responses = []

    for template_id in templates:
        template_key = TEMPLATE_ID_MAP.get(template_id)
        if not template_key:
            responses.append({
                "template_id": template_id,
                "generated": False,
                "image_url": None
            })
            continue

        item = {
            "template_key": template_key,
            "template_id": template_id,
            "payload": payload
        }

        result = await process_template(item)

        responses.append({
            "template_id": result.get("template_id"),
            "generated": result.get("status") == "success",
            "image_url": result.get("image_url") if result.get("status") == "success" else None
        })

    return responses

