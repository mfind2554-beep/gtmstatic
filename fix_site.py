import os
import shutil

# Directories to flatten
base_dirs = ["expertise", "industries", "projects"]

def flatten_and_update(base, site_root):
    # Step 1: Flatten folders
    for folder in os.listdir(base):
        folder_path = os.path.join(base, folder)
        index_file = os.path.join(folder_path, "index.html")
        
        if os.path.isdir(folder_path) and os.path.exists(index_file):
            # New filename: foldername.html (lowercase for consistency)
            new_filename = f"{folder.lower()}.html"
            new_path = os.path.join(base, new_filename)
            
            shutil.move(index_file, new_path)
            print(f"Moved {index_file} → {new_path}")
            os.rmdir(folder_path)

    # Step 2: Update links across the entire site
    for root, _, files in os.walk(site_root):
        for file in files:
            if file.endswith(".html"):
                filepath = os.path.join(root, file)
                with open(filepath, "r", encoding="utf-8") as f:
                    content = f.read()

                # Replace links like /expertise/Marketing/ → /expertise/marketing.html
                for fname in os.listdir(base):
                    folder_path = os.path.join(base, fname)
                    if os.path.isdir(folder_path):
                        old_link = f"/{base}/{fname}/"
                        new_link = f"/{base}/{fname.lower()}.html"
                        content = content.replace(old_link, new_link)

                with open(filepath, "w", encoding="utf-8") as f:
                    f.write(content)

                print(f"Updated links in {filepath}")

# Run for each directory
site_root = os.getcwd()
for base in base_dirs:
    flatten_and_update(base, site_root)

print("✅ All done! Files flattened and links updated across the site.")
