import zipfile
import os
import shutil

docx_path = "Menu De Restaurant – Modèle Avec Images.docx"
output_dir = "website/images"

# Create output directory if it doesn't exist
if not os.path.exists(output_dir):
    os.makedirs(output_dir)

print(f"Opening {docx_path}...")

try:
    with zipfile.ZipFile(docx_path, 'r') as zip_ref:
        # Look for files in word/media/
        media_files = [f for f in zip_ref.namelist() if f.startswith('word/media/')]
        
        print(f"Found {len(media_files)} images.")
        
        for file in media_files:
            filename = os.path.basename(file)
            target_path = os.path.join(output_dir, filename)
            
            with zip_ref.open(file) as source, open(target_path, "wb") as target:
                shutil.copyfileobj(source, target)
            
            print(f"Extracted: {filename}")
            
    print("Extraction complete.")
    
    # List extracted files
    print("\nFiles in output directory:")
    for f in os.listdir(output_dir):
        print(f)

except FileNotFoundError:
    print(f"Error: File {docx_path} not found.")
except Exception as e:
    print(f"Error: {e}")
