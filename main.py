import os
import requests
import json

# --- Configuration ---
# In a real scenario, replace this with the actual Kling Image 4.0 API endpoint.
# For this example, we'll use a placeholder or a mock URL.
KLING_API_ENDPOINT = os.getenv("KLING_API_ENDPOINT", "https://api.klingimage.com/v4/generate")
KLING_API_KEY = os.getenv("KLING_API_KEY") # Get API key from environment variable

def generate_kling_image(prompt: str, model: str = "standard", resolution: str = "1024x1024", num_images: int = 1, style: str = "cinematic", negative_prompt: str = "") -> dict:
    """
    Simulates calling the Kling Image 4.0 API to generate an image.
    In a real application, this would make an actual HTTP request.
    """
    if not KLING_API_KEY:
        print("Error: KLING_API_KEY environment variable not set.")
        print("Please set it before running: export KLING_API_KEY='your_api_key_here'")
        return {"status": "error", "message": "API Key missing"}

    headers = {
        "Authorization": f"Bearer {KLING_API_KEY}",
        "Content-Type": "application/json"
    }

    payload = {
        "prompt": prompt, # The core text command for image generation
        "model": model,   # Specifies the AI model to use (e.g., 'standard', 'artistic')
        "resolution": resolution, # Output image dimensions (e.g., '512x512', '1024x1024')
        "num_images": num_images, # Number of images to generate for the prompt
        "style": style,           # Artistic style (e.g., 'cinematic', 'anime', 'photorealistic')
        "negative_prompt": negative_prompt # Text to guide the AI away from certain elements
    }

    print(f"--- Simulating API Call to: {KLING_API_ENDPOINT} ---")
    print(f"Request Payload:\n{json.dumps(payload, indent=2)}")

    try:
        # In a real scenario, uncomment the line below to make the actual API call:
        # response = requests.post(KLING_API_ENDPOINT, headers=headers, json=payload)
        # response.raise_for_status() # Raise an exception for HTTP errors (4xx or 5xx)
        # result = response.json()

        # For this example, we'll simulate a successful response
        print("\n--- Simulating API Response ---")
        result = {
            "status": "success",
            "image_urls": [f"https://cdn.klingimage.com/generated/{hash(prompt + str(payload))}.png"],
            "credits_used": 1
        }
        print(f"Simulated Response:\n{json.dumps(result, indent=2)}")

        return result

    except requests.exceptions.RequestException as e:
        print(f"API Request failed: {e}")
        return {"status": "error", "message": str(e)}
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
        return {"status": "error", "message": str(e)}

if __name__ == "__main__":
    print("--- Kling Image 4.0 API Example ---")

    # Example 1: Basic image generation
    print("\n[Example 1: Generating a futuristic cityscape]")
    image_data_1 = generate_kling_image(
        prompt="A futuristic cityscape at sunset, neon lights, flying cars, cyberpunk style",
        resolution="1024x768",
        style="cyberpunk",
        num_images=1
    )
    if image_data_1 and image_data_1.get("status") == "success":
        print(f"Successfully requested image. URL: {image_data_1['image_urls'][0]}")
    else:
        print("Image generation failed for Example 1.")

    # Example 2: Generating a portrait with a negative prompt
    print("\n[Example 2: Generating a fantasy portrait, avoiding blurry elements]")
    image_data_2 = generate_kling_image(
        prompt="A majestic wizard with a long beard, holding a glowing staff, intricate details, fantasy art",
        model="artistic",
        resolution="768x1024",
        num_images=1,
        style="fantasy",
        negative_prompt="blurry, low quality, deformed, ugly, extra limbs" # Guiding the AI away from undesirable traits
    )
    if image_data_2 and image_data_2.get("status") == "success":
        print(f"Successfully requested image. URL: {image_data_2['image_urls'][0]}")
    else:
        print("Image generation failed for Example 2.")

    # Example 3: Generating multiple images with a different style
    print("\n[Example 3: Generating multiple images of a cute cat, anime style]")
    image_data_3 = generate_kling_image(
        prompt="A cute fluffy cat playing with a yarn ball, big eyes, vibrant colors",
        resolution="512x512",
        num_images=2, # Requesting multiple images
        style="anime"
    )
    if image_data_3 and image_data_3.get("status") == "success":
        print(f"Successfully requested {len(image_data_3['image_urls'])} images.")
        for i, url in enumerate(image_data_3['image_urls']):
            print(f"  Image {i+1} URL: {url}")
    else:
        print("Image generation failed for Example 3.")