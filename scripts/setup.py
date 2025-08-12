import os

# Define the folder structure
structure = {
    "ehr_voice_assistant": {
        "app": {
            "voice_processing": [],
            "database": [],
            "marketplace": [],
            "ehr": [],
            "utils": [],
        },
        "tests": [],
        "scripts": [],
        "config": [],
    }
}

# Function to create folders
def create_folders(base_path, structure):
    for folder, subfolders in structure.items():
        folder_path = os.path.join(base_path, folder)
        os.makedirs(folder_path, exist_ok=True)
        print(f"Created: {folder_path}")
        if subfolders:
            create_folders(folder_path, subfolders)

# Main execution
if __name__ == "__main__":
    base_path = os.getcwd()  # Current working directory
    create_folders(base_path, structure)
    print("Folder structure created successfully!")