import os
from pathlib import Path


def print_tree(root_dir, prefix=''):
    """Recursively prints the directory structure in a tree format."""
    # Get the list of all files and directories in the root directory
    items = os.listdir(root_dir)

    # Sort the items to have a consistent order
    items.sort()

    # Iterate over each item in the directory
    for i, item in enumerate(items):
        # Construct the full path of the item
        item_path = os.path.join(root_dir, item)
        # Check if the item is the last in the directory listing
        is_last = i == len(items) - 1

        # Print the current item with the appropriate prefix
        connector = '└── ' if is_last else '├── '
        print(prefix + connector + item)

        # If the item is a directory, recursively print its contents
        if os.path.isdir(item_path):
            new_prefix = prefix + ('    ' if is_last else '│   ')
            print_tree(item_path, new_prefix)


# Specify the directory you want to print the structure of
root_directory = Path(__file__).parent.parent

print_tree(root_directory)
