from rembg import remove
from PIL import Image

input_path = 'iphone.jpg'
output_path = 'iphone.png'

input = Image.open(input_path)
output = remove(input)
output.save(output_path)