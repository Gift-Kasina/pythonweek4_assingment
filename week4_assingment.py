def file_modifier():
    try:
        # Get filename from user
        filename = input("Enter the filename to read: ").strip()
        
        # Check if filename is empty
        if not filename:
            raise ValueError("Filename cannot be empty!")
        
        # Read the original file
        print(f"Reading file: {filename}")
        with open(filename, 'r', encoding='utf-8') as file:
            content = file.read()
        
        # Modify the content 
        print("Modifying content...")
        lines = content.split('\n')
        modified_lines = []
        
        for i, line in enumerate(lines, 1):
            if line.strip():  # Only process non-empty lines
                modified_line = f"{i}. {line.upper()}"
                modified_lines.append(modified_line)
        
        modified_content = '\n'.join(modified_lines)
        
        # Create output filename
        if '.' in filename:
            name, ext = filename.rsplit('.', 1)
            output_filename = f"{name}_modified.{ext}"
        else:
            output_filename = f"{filename}_modified"
        
        # Write to new file
        print(f"Writing to: {output_filename}")
        with open(output_filename, 'w', encoding='utf-8') as output_file:
            output_file.write(modified_content)
        
        print(f"Success! Modified file saved as: {output_filename}")
        print(f"Original lines: {len(lines)}, Modified lines: {len(modified_lines)}")
        
    except FileNotFoundError:
        print(f"Error: The file '{filename}' was not found.")
        print("Please check the filename and try again.")
        
    except PermissionError:
        print(f"Error: Permission denied to read '{filename}'.")
        print("Check file permissions or try a different file.")
        
    except UnicodeDecodeError:
        print(f"Error: Cannot read '{filename}' as text file.")
        print("This might be a binary file. Try a text file instead.")
        
    except IsADirectoryError:
        print(f"Error: '{filename}' is a directory, not a file.")
        
    except ValueError as e:
        print(f"Error: {e}")
        
    except Exception as e:
        print(f"Unexpected error: {e}")
        print("Please try again with a different file.")

def main():
    """Main function to run the file modifier program."""
    print("=" * 50)
    print("FILE MODIFIER PROGRAM")
    print("=" * 50)
    
    while True:
        file_modifier()
        
        # Ask if user wants to continue
        continue_choice = input("\n Would you like to process another file? (y/n): ").lower()
        if continue_choice not in ['y', 'yes']:
            print("Thank you for using the File Modifier!")
            break
        print()

if __name__ == "__main__":
    main()