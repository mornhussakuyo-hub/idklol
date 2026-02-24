import random


def main():
    # File name in the same directory
    filename = "code.txt"

    try:
        # Open and read the file
        with open(filename, 'r') as file:
            lines = file.readlines()

        # Remove newline characters and filter out empty lines
        qq_numbers = [line.strip() for line in lines if line.strip()]

        # Check if there are any QQ numbers
        if not qq_numbers:
            print("Error: The file is empty or contains no valid QQ numbers.")
            return

        # Handle cases with fewer than 10 QQ numbers
        if len(qq_numbers) < 10:
            print(f"Warning: Only {len(qq_numbers)} QQ numbers available. Outputting all of them.")
            selected = qq_numbers
        else:
            # Randomly select 10 unique QQ numbers
            selected = random.sample(qq_numbers, 10)

        # Output the selected QQ numbers
        print("Randomly selected QQ numbers:")
        for qq in selected:
            print(qq)

    except FileNotFoundError:
        print(f"Error: File '{filename}' not found in the current directory.")
    except IOError as e:
        print(f"Error: An I/O error occurred while reading the file: {e}")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")


if __name__ == "__main__":
    main()