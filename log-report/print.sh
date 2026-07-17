#!/bin/bash

# Loop through all files in the current directory and subdirectories
find . -type f | while read -r file; do
    # Print the custom header label
    echo -e "filename:\n$file"
    echo "----------------------------------------"
    
    # Print the file contents
    cat "$file"
    
    echo -e "\n========================================\n"
done