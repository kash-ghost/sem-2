def manage_file_not_found(filename):
    try:
        with open(filename,'r') as file:
            content =file.read()
            print(f"Successfully read content from'{filename}':")
            print("file")
            print(content[:50]+"..."if len(content)>50 else content)
    except FileNotFoundError:
        print(f"\nERROR-the file'{filename}'was not found.")
        print("Please check the file path and ensure the file exists")    
    except Exception as e:
        print(f"\nAn unexpected error occurred-{e}")
manage_file_not_found("non_existent_data.txt")