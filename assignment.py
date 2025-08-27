# File Handling and Error Management Program
# This program demonstrates reading, processing, and writing files with proper error handling

def main():
    """
    Main function that orchestrates the file handling process
    """
    print("=" * 60)
    print("FILE READ & WRITE CHALLENGE 🖋️")
    print("=" * 60)
    
    # Ask user for filename with error handling
    filename = get_valid_filename()
    
    # Read file content with error handling
    content = read_file_safely(filename)
    if content is None:
        return  # Exit if file reading failed
    
    # Process the content
    processed_content, word_count = process_content(content)
    
    # Write to output file
    write_output_file(processed_content, word_count)
    
    print("\n" + "=" * 60)
    print("PROGRAM COMPLETED SUCCESSFULLY! 🎉")
    print("=" * 60)

def get_valid_filename():
    """
    Prompts the user for a filename and validates input
    Returns a valid filename
    """
    while True:
        filename = input("\nPlease enter the filename to read (e.g., input.txt): ").strip()
        
        # Basic validation
        if not filename:
            print("❌ Error: Filename cannot be empty. Please try again.")
            continue
            
        # Check if file has a valid extension (optional but helpful)
        if not any(filename.endswith(ext) for ext in ['.txt', '.md', '.csv', '.json']):
            print("⚠️  Warning: This doesn't look like a text file. It might not be readable.")
            confirm = input("Do you want to continue anyway? (y/n): ").lower()
            if confirm != 'y':
                continue
                
        return filename

def read_file_safely(filename):
    """
    Attempts to read a file with comprehensive error handling
    Returns file content if successful, None otherwise
    """
    try:
        # Try to open and read the file
        with open(filename, 'r') as file:
            content = file.read()
            
        print(f"✅ Successfully read {filename}")
        return content
        
    except FileNotFoundError:
        # Handle case where file doesn't exist
        print(f"❌ Error: The file '{filename}' was not found.")
        print("Please check the filename and try again.")
        
    except PermissionError:
        # Handle case where we don't have permission to read the file
        print(f"❌ Error: Permission denied to read '{filename}'.")
        print("You may need to change file permissions or run as administrator.")
        
    except IsADirectoryError:
        # Handle case where the user provided a directory name instead of a file
        print(f"❌ Error: '{filename}' is a directory, not a file.")
        print("Please provide a filename, not a folder name.")
        
    except UnicodeDecodeError:
        # Handle case where the file contains non-text content
        print(f"❌ Error: Could not read '{filename}' as a text file.")
        print("The file may be a binary file (like an image or executable).")
        
    except Exception as e:
        # Handle any other unexpected errors
        print(f"❌ An unexpected error occurred: {str(e)}")
        print("Please try again with a different file.")
        
    return None

def process_content(content):
    """
    Processes the file content: counts words and converts to uppercase
    Returns processed content and word count
    """
    # Count words by splitting the content
    words = content.split()
    word_count = len(words)
    
    # Convert to uppercase
    uppercase_content = content.upper()
    
    print(f"📊 Word count: {word_count}")
    print("🔠 Text converted to uppercase")
    
    return uppercase_content, word_count

def write_output_file(content, word_count):
    """
    Writes the processed content to an output file
    """
    output_filename = "output.txt"
    
    try:
        with open(output_filename, 'w') as output_file:
            # Write the uppercase content
            output_file.write(content)
            
            # Add a separator and statistics
            output_file.write("\n\n" + "=" * 40 + "\n")
            output_file.write("FILE PROCESSING STATISTICS\n")
            output_file.write("=" * 40 + "\n")
            output_file.write(f"Total words: {word_count}\n")
            
        print(f"✅ Successfully created {output_filename}")
        print(f"📝 Processed content saved with {word_count} words")
        
    except Exception as e:
        print(f"❌ Error writing to {output_filename}: {str(e)}")
        print("Please check if you have write permissions in this directory.")

# Run the program if this script is executed directly
if __name__ == "__main__":
    main()