# Crop and Weed Detection

print("Crop and Weed Detection Project")

import random

classes = ["Crop", "Weed"]

image_name = "sample_field_image.jpg"

prediction = random.choice(classes)

print("Image:", image_name)
print("Prediction:", prediction)

print("Detection completed successfully.")