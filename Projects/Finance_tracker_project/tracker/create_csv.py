import os
class FileCreation:

    DEFAULT_PATH = "/Users/anirudh/Downloads/DataScience Course/Projects/Finance_tracker_project/data"

    def __init__(self,filename="data.csv",directory = DEFAULT_PATH):
        self.filename =filename
        self.directory = directory
        self.filepath = os.path.join(self.directory, filename)

    def create_csv(self,headers="Type,Category,Amount"):
        try:
            with open(self.filepath, "w") as f:
                f.write(headers)
        except Exception as e:
            print(f"Error creating file: {e}")


    
            
# if __name__ == "__main__":
#     # Create the file creator instance with just a filename
#     file_creator = FileCreation(filename="data.csv")
    
#     # Create the CSV file
#     success = file_creator.create_csv()
    
#     if success:
#         print(f"✅ CSV file created successfully at {file_creator.filepath}")
#     else:
#         print("❌ Failed to create CSV file")