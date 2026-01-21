import os
from pdf2image import convert_from_path

# Set your input and output folder
input_folder = 'D:/College/7th Sem/Flood Modelling/Baisakh/inundation result-20250419T160135Z-001/inundation result'
output_folder = 'D:/College/7th Sem/Flood Modelling/Baisakh/inundation result-20250419T160135Z-001/inundation result/png_output'

# Create output folder if it doesn't exist
os.makedirs(output_folder, exist_ok=True)

# Loop through all PDF files in the folder
for filename in os.listdir(input_folder):
    if filename.lower().endswith('.pdf'):
        pdf_path = os.path.join(input_folder, filename)
        base_name = os.path.splitext(filename)[0]
        
        # Convert PDF to images
        images = convert_from_path(pdf_path, dpi=300)
        
        # Save each page as PNG
        for i, image in enumerate(images):
            output_path = os.path.join(output_folder, f'{base_name}_page_{i+1}.png')
            image.save(output_path, 'PNG')
            print(f"Saved: {output_path}")