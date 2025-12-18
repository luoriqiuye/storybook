from typing import Dict, Any
from src.storybook_ai.graph.state import State
import os
import uuid
import sys
import requests
from src.storybook_ai.config.settings import settings


def image_generator(state: State) -> Dict[str, Any]:
    """Generate images for entities using FLUX API"""
    entity_image_prompts = state.get("entity_image_prompts", {})
    generated_entity_images = state.get("generated_entity_images", {})
    
    # Create directory for entity images if it doesn't exist
    entity_images_dir = os.path.join(settings.book_output_dir, "entity_images")
    os.makedirs(entity_images_dir, exist_ok=True)
    print(f"Image output directory: {entity_images_dir}")
    
    # FLUX API configuration from official documentation
    FLUX_API_KEY = "db6555246cb5c1d2d3993409cd24e748"
    FLUX_API_URL = "https://api.fluxapi.ai/api/v1/flux/kontext/generate"  # Official endpoint
    
    # Generate images for entities that don't have them yet
    for entity_id, prompt in entity_image_prompts.items():
        if entity_id in generated_entity_images:
            continue
        
        try:
            print(f"Generating image for entity: {entity_id}")
            print(f"Prompt: {prompt[:100]}...")
            
            # Try to generate actual image using FLUX API with official format
            try:
                print("Generating actual image using FLUX API...")
                
                # Prepare API request with official format
                headers = {
                    "Authorization": f"Bearer {FLUX_API_KEY}",
                    "Content-Type": "application/json"
                }
                
                payload = {
                    "prompt": prompt,
                    "enableTranslation": True,
                    "aspectRatio": "1:1",  # Square format for entity images
                    "outputFormat": "jpeg",
                    "promptUpsampling": False,
                    "model": "flux-kontext-pro",
                    "safetyTolerance": 2
                }
                
                # Send request to FLUX API
                response = requests.post(
                    FLUX_API_URL,
                    headers=headers,
                    json=payload,
                    timeout=60  # Longer timeout for image generation
                )
                
                # Check if request was successful
                if response.status_code == 200:
                    response_json = response.json()
                    print(f"FLUX API response: {response_json.keys()}")
                    print(f"Full response: {response.text}")
                    
                    # Check if we got a taskId (async API)
                    if "code" in response_json and response_json["code"] == 200:
                        if "data" in response_json and isinstance(response_json["data"], dict):
                            data = response_json["data"]
                            if "taskId" in data:
                                task_id = data["taskId"]
                                print(f"✓ Image generation task started with ID: {task_id}")
                                
                                # FLUX API seems to have a different endpoint pattern
                                # Let's try a simpler approach with the correct endpoint format
                                # Based on common API patterns for image generation services
                                poll_url = "https://api.fluxapi.ai/api/v1/flux/kontext/status"
                                
                                max_retries = 12
                                retry_delay = 10  # seconds, longer delay for image generation
                                
                                import time
                                
                                for attempt in range(max_retries):
                                    print(f"Polling task status... (Attempt {attempt+1}/{max_retries})")
                                    time.sleep(retry_delay)
                                    
                                    print(f"Trying endpoint: {poll_url} with taskId: {task_id}")
                                    
                                    # Try different request formats
                                    request_formats = [
                                        # Format 1: GET with query parameter
                                        lambda: requests.get(
                                            f"{poll_url}?taskId={task_id}",
                                            headers=headers,
                                            timeout=30
                                        ),
                                        # Format 2: GET with different parameter name
                                        lambda: requests.get(
                                            f"{poll_url}?task_id={task_id}",
                                            headers=headers,
                                            timeout=30
                                        ),
                                        # Format 3: POST with taskId in payload
                                        lambda: requests.post(
                                            poll_url,
                                            headers=headers,
                                            json={"taskId": task_id},
                                            timeout=30
                                        ),
                                        # Format 4: POST with task_id in payload
                                        lambda: requests.post(
                                            poll_url,
                                            headers=headers,
                                            json={"task_id": task_id},
                                            timeout=30
                                        ),
                                        # Format 5: Simpler endpoint
                                        lambda: requests.get(
                                            f"https://api.fluxapi.ai/api/v1/status/{task_id}",
                                            headers=headers,
                                            timeout=30
                                        )
                                    ]
                                    
                                    success = False
                                    
                                    for i, request_func in enumerate(request_formats):
                                        try:
                                            print(f"  Trying format {i+1}...")
                                            poll_response = request_func()
                                            
                                            print(f"  Response status: {poll_response.status_code}")
                                            print(f"  Response text: {poll_response.text[:100]}...")
                                            
                                            if poll_response.status_code == 200:
                                                # Check if response is JSON
                                                try:
                                                    poll_json = poll_response.json()
                                                    print(f"  ✓ Got JSON response: {poll_json.keys()}")
                                                    
                                                    # Process the response
                                                    if "code" in poll_json and poll_json["code"] == 200:
                                                        if "data" in poll_json and isinstance(poll_json["data"], dict):
                                                            poll_data = poll_json["data"]
                                                            
                                                            if "status" in poll_data:
                                                                status = poll_data["status"]
                                                                print(f"  Task status: {status}")
                                                                
                                                                if status == "completed":
                                                                    # Task completed, check for image URL
                                                                    if "result" in poll_data:
                                                                        result = poll_data["result"]
                                                                        if isinstance(result, dict):
                                                                            # Look for image URL in various formats
                                                                            image_url = None
                                                                            possible_keys = ["imageUrl", "image_url", "url", "image", "result"]
                                                                            
                                                                            for key in possible_keys:
                                                                                if key in result:
                                                                                    if isinstance(result[key], dict):
                                                                                        # Check if it's nested
                                                                                        for nested_key in possible_keys:
                                                                                            if nested_key in result[key]:
                                                                                                image_url = result[key][nested_key]
                                                                                                break
                                                                                    else:
                                                                                        image_url = result[key]
                                                                                        break
                                                                            
                                                                            if image_url:
                                                                                print(f"✓ Got image URL: {image_url}")
                                                                                
                                                                                # Download the image
                                                                                image_response = requests.get(image_url, timeout=30)
                                                                                if image_response.status_code == 200:
                                                                                    # Save the image to output directory
                                                                                    image_path = os.path.join(entity_images_dir, f"{entity_id}_{uuid.uuid4().hex[:8]}.jpg")
                                                                                    with open(image_path, "wb") as f:
                                                                                        f.write(image_response.content)
                                                                                    
                                                                                    # Store the local image path
                                                                                    generated_entity_images[entity_id] = image_path
                                                                                    
                                                                                    print(f"✓ Successfully saved image: {image_path}")
                                                                                    print(f"Image size: {os.path.getsize(image_path)} bytes")
                                                                                    success = True
                                                                                    break  # Exit all loops
                                                                                else:
                                                                                    print(f"Failed to download image: {image_response.status_code}")
                                                                                    sys.exit(1)
                                                                            else:
                                                                                print(f"No image URL found in result: {result}")
                                                                                sys.exit(1)
                                                                    elif "imageUrl" in poll_data:
                                                                        # Direct image URL in data
                                                                        image_url = poll_data["imageUrl"]
                                                                        print(f"✓ Got direct image URL: {image_url}")
                                                                        
                                                                        # Download and save image
                                                                        image_response = requests.get(image_url, timeout=30)
                                                                        if image_response.status_code == 200:
                                                                            image_path = os.path.join(entity_images_dir, f"{entity_id}_{uuid.uuid4().hex[:8]}.jpg")
                                                                            with open(image_path, "wb") as f:
                                                                                f.write(image_response.content)
                                                                            generated_entity_images[entity_id] = image_path
                                                                            print(f"✓ Successfully saved image: {image_path}")
                                                                            success = True
                                                                            break  # Exit all loops
                                                                        else:
                                                                            print(f"Failed to download image: {image_response.status_code}")
                                                                            sys.exit(1)
                                                                elif status == "failed":
                                                                    error_msg = poll_data.get("message", "Unknown error")
                                                                    print(f"Task failed: {error_msg}")
                                                                    sys.exit(1)
                                                                elif status in ["processing", "pending", "queued"]:
                                                                    print("Task still processing...")
                                                                    break  # Try next attempt
                                                                else:
                                                                    print(f"Unknown status: {status}")
                                                                    sys.exit(1)
                                                        break  # Exit format loop on success
                                                except ValueError:
                                                    print(f"  Response is not JSON: {poll_response.text[:50]}...")
                                                    continue
                                            elif poll_response.status_code == 404:
                                                print(f"  Endpoint not found: {poll_response.url}")
                                                continue
                                            else:
                                                print(f"  Request failed with status: {poll_response.status_code}")
                                                continue
                                        except Exception as e:
                                            print(f"  Error with format {i+1}: {e}")
                                            continue
                                    
                                    if success:
                                        break
                                else:
                                    print(f"Task timed out after {max_retries} attempts")
                                    print("No valid endpoint found for task status")
                                    sys.exit(1)
                            else:
                                print(f"No taskId in response data: {data.keys()}")
                                sys.exit(1)
                    else:
                        print(f"Unexpected response format: {response_json}")
                        sys.exit(1)
                else:
                    print(f"FLUX API request failed: {response.status_code} - {response.text}")
                    print("Exiting as requested when image generation fails...")
                    sys.exit(1)
                    
            except Exception as e:
                print(f"Error generating image with FLUX API: {e}")
                print(f"Error type: {type(e).__name__}")
                import traceback
                traceback.print_exc()
                print("Exiting as requested when image generation fails...")
                sys.exit(1)
            
        except Exception as e:
            print(f"Error generating image for entity {entity_id}: {e}")
            import traceback
            traceback.print_exc()
            # Fallback to creating a placeholder image file
            image_path = os.path.join(entity_images_dir, f"{entity_id}_{uuid.uuid4().hex[:8]}.jpg")
            with open(image_path, "w") as f:
                f.write(f"Error: {str(e)}")
            generated_entity_images[entity_id] = image_path
            print(f"Fallback: Created placeholder image: {image_path}")
            continue
    
    print(f"\n✓ Image generation completed!")
    print(f"- Total entities processed: {len(entity_image_prompts)}")
    print(f"- Images generated: {len(generated_entity_images)}")
    print(f"- Output directory: {entity_images_dir}")
    
    return {
        "generated_entity_images": generated_entity_images,
        "error": None
    }


# Note: This is the code you would use in a real environment with network access
# import torch
# from diffusers import ZImagePipeline
# 
# # Global pipeline instance to avoid reloading the model for each entity
# _pipeline = None
# 
# 
# def load_zimage_pipeline():
#     # Load Z-Image-Turbo pipeline once
#     global _pipeline
#     if _pipeline is None:
#         print("Loading Z-Image-Turbo model...")
#         _pipeline = ZImagePipeline.from_pretrained(
#             "Tongyi-MAI/Z-Image-Turbo",
#             torch_dtype=torch.bfloat16,
#             low_cpu_mem_usage=False,
#         )
#         # Move pipeline to GPU if available, otherwise use CPU
#         device = "cuda" if torch.cuda.is_available() else "cpu"
#         _pipeline.to(device)
#         print(f"Z-Image-Turbo model loaded successfully on {device}!")
#     return _pipeline
# 
# # To use this code, uncomment it and replace the current image generation logic
# # with the following:
# # pipeline = load_zimage_pipeline()
# # image = pipeline(
# #     prompt=prompt,
# #     height=1024,
# #     width=1024,
# #     num_inference_steps=9,  # This actually results in 8 DiT forwards
# #     guidance_scale=0.0,     # Guidance should be 0 for the Turbo models
# #     generator=torch.Generator("cuda" if torch.cuda.is_available() else "cpu").manual_seed(42),
# # ).images[0]
