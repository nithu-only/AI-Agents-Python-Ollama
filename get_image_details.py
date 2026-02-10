from ollama import chat

model_name = "qwen2.5vl:3b"
def get_image_info(question,image_path):

    """
    This get_image_info
    
    :param question: Description
    :param image_path: Description
    """
    response = chat(
        model=model_name,
        messages=[
            {
                "role": "user",
                "content": question,
                "images": [image_path]
            }
        ]
    )
    return response
question_on_image = "Extract text from this image"
image_path = "./sample.jpg"
response=get_image_info(question_on_image,image_path)
print(response.message.content)