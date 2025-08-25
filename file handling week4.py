def modify_content(content):
    # Example modification: convert text to uppercase
    return content.upper()

def main():
    input_filename = input("Enter the name of the file to read: ")

    try:
        with open(input_filename, 'r') as infile:
            content = infile.read()
    except FileNotFoundError:
        print(f"❌ Error: The file '{input_filename}' does not exist.")
        return
    except IOError:
        print(f"❌ Error: The file '{input_filename}' could not be read.")
        return

    modified_content = modify_content(content)

    output_filename = input("Enter the name of the new file to write to: ")
    try:
        with open(output_filename, 'w') as outfile:
            outfile.write(modified_content)
        print(f"✅ Success: Modified content written to '{output_filename}'.")
    except IOError:
        print(f"❌ Error: Could not write to file '{output_filename}'.")

if __name__ == "__main__":
    main()