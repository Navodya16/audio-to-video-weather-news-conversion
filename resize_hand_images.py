from PIL import Image
import os

folder_path = 'Handshapes'

file_names = [f for f in os.listdir(folder_path) if os.path.isfile(os.path.join(folder_path, f))]

t=1
for name in file_names:
    # Open the original image
    path='Handshapes/'+name
    image = Image.open(path)

    # Resize the image
    resized_image = image.resize((1512, 2016))

    save_name='Outputs/'+str(t)+'.jpg'
    # Save the resized image to a file
    resized_image.save(save_name)
    t=t+1

print("Done!!!")