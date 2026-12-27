import os
import retry
from openai import OpenAI
from utils import *


def _get_openai_client():
    api_key = os.environ.get("OPENAI_API_KEY", "")
    base_url = os.environ.get("OPENAI_BASE_URL")
    if base_url:
        return OpenAI(api_key=api_key, base_url=base_url)
    return OpenAI(api_key=api_key)


@retry.retry(tries=5, delay=2)
def gemini_call(prompt, image_path, image_path2=None):
    try:
        api_key = os.environ.get("GEMINI_API_KEY", "")
        
        gemini_client = OpenAI(
            api_key = api_key,
            base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
        )
        # Convert image to base64
        image_data = encode_image(image_path)
        response = gemini_client.chat.completions.create(
            model="gemini-2.0-flash",
            messages=[
                {
                    "role": "user",
                    "content": [
                        {"type": "text", "text": prompt},
                        {
                            "type": "image_url",
                            "image_url": {
                                "url": f"data:image/jpeg;base64,{image_data}"
                            }
                        }
                    ]
                }
            ],
            max_tokens=4096,
            temperature=0
        )
        return response.choices[0].message.content
    except Exception as e:
        print(f"Gemini call error: {str(e)}")
        raise


@retry.retry(tries=5, delay=2)
def gemini_final_call(prompt, image_path2=None):
    try:
        api_key = os.environ.get("GEMINI_API_KEY", "")
        gemini_client = OpenAI(
            api_key=api_key,
            base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
        )
        response = gemini_client.chat.completions.create(
            model="gemini-2.0-flash",
            messages=[
                {
                    "role": "user",
                    "content": [
                        {"type": "text", "text": prompt}
                    ]
                }
            ],
            max_tokens=4096,
            temperature=0
        )
        return response.choices[0].message.content
    except Exception as e:
        print(f"Gemini call error: {str(e)}")
        raise

@retry.retry(tries=5, delay=2)
def qwenvl_call(prompt, image_path, image_path2=None):
    try:
        openai_api_key = os.environ.get("VLLM_API_KEY", "EMPTY")
        openai_api_base = os.environ.get("VLLM_BASE_URL", "http://localhost:8000/v1")
        model_path = os.environ.get("SLIDEMASTER_MODEL", "../SlideMaster/output/ppt2code_512_w_intro")
        client = OpenAI(
            api_key=openai_api_key,
            base_url=openai_api_base,
        )
        # Convert image to base64
        image_data = encode_image(image_path)
        response = client.chat.completions.create(
            model=model_path,
            messages=[
                {
                    "role": "user",
                    "content": [
                        {"type": "text", "text": prompt},
                        {
                            "type": "image_url",
                            "image_url": {
                                "url": f"data:image/jpeg;base64,{image_data}"
                            }
                        }
                    ]
                }
            ],
            max_tokens=4096,
            temperature=0
        )
        return response.choices[0].message.content
    
    except Exception as e:
        print(f"PPT2code call error: {str(e)}")
        if "longer than the maximum model length" in str(e):
            return "null"
        raise


@retry.retry(tries=5, delay=2)
def qwenvl_final_call(prompt, image_path2=None):
    try:
        openai_api_key = os.environ.get("VLLM_API_KEY", "EMPTY")
        openai_api_base = os.environ.get("VLLM_BASE_URL", "http://localhost:8000/v1")
        model_path = os.environ.get("SLIDEMASTER_MODEL", "../SlideMaster/output/ppt2code_512_w_intro")
        client = OpenAI(
            api_key=openai_api_key,
            base_url=openai_api_base,
        )
        
        response = client.chat.completions.create(
            model=model_path,
            messages=[
                {
                    "role": "user",
                    "content": [
                        {"type": "text", "text": prompt}
                    ]
                }
            ],
            max_tokens=4096,
            temperature=0
        )
        return response.choices[0].message.content
    except Exception as e:
        print(f"ppt2code call error: {str(e)}")
        if "longer than the maximum model length" in str(e):
            return "null"
        raise

ppt2code_call = qwenvl_call
ppt2code_final_call = qwenvl_final_call


@retry.retry(tries=2, delay=2)
def gpt_call(prompt, image_path, image_path2=None):
    try:
        openai_client = _get_openai_client()
        # Encode image to base64
        image_data = encode_image(image_path)
        response = openai_client.chat.completions.create(
            model="gpt-4o-2024-11-20",
            messages=[
                {
                    "role": "user",
                    "content": [
                        {"type": "text", "text": prompt},
                        {
                            "type": "image_url",
                            "image_url": {
                                "url": f"data:image/jpeg;base64,{image_data}"
                            }
                        }
                    ]
                }
            ],
            max_tokens=4096,
            temperature=0
        )
        return response.choices[0].message.content
    except Exception as e:
        print(f"GPT call error: {str(e)}")
        raise


@retry.retry(tries=2, delay=2)
def gpt_final_call(prompt, image_path2=None):
    try:
        openai_client = _get_openai_client()
        response = openai_client.chat.completions.create(
            model="gpt-4o-2024-11-20",
            messages=[
                {
                    "role": "user",
                    "content": [
                        {"type": "text", "text": prompt}
                    ]
                }
            ],
            max_tokens=4096,
            temperature=0
        )
        return response.choices[0].message.content
    except Exception as e:
        print(f"GPT call error: {str(e)}")
        raise

