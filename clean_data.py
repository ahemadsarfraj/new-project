import csv
import os

def clean_data(input_file, output_file):
    print(f"Reading data from {input_file}...")
    
    # Check if the file exists
    if not os.path.exists(input_file):
         print(f"Error: The file {input_file} was not found.")
         return

    rows = []
    headers = []
    
    try:
        # Open the file in read mode
        with open(input_file, mode='r', newline='', encoding='utf-8') as f:
            reader = csv.reader(f)
            try:
                # Read the first line as headers (column names)
                headers = next(reader)
            except StopIteration:
                print("Error: File is empty.")
                return
            
            # Step 1: Clean the column names (headers)
            # We remove extra spaces and make them all lowercase (small letters)
            headers = [h.strip().lower() for h in headers]
            
            # Read the rest of the data rows
            for row in reader:
                rows.append(row)
    except Exception as e:
        print(f"Error reading file: {e}")
        return

    print(f"Original row count: {len(rows)}")

    # Step 2: Remove duplicate rows (rows that are exactly the same)
    unique_rows = []
    seen = set() # A set is used to remember rows we have already seen
    
    for row in rows:
        cleaned_row = []
        for item in row:
            # Remove extra empty spaces from the start and end of each value
            item = item.strip()
            cleaned_row.append(item)
            
        # Convert list to tuple because sets only accept tuples (lists change, tuples don't)
        row_tuple = tuple(cleaned_row)
        
        # If we haven't seen this row before, add it to our list
        if row_tuple not in seen:
            seen.add(row_tuple)
            unique_rows.append(cleaned_row)
    
    print(f"Rows after removing duplicates: {len(unique_rows)}")
    
    # Step 3: Standardize text columns
    # We want to make text in these columns lowercase so they are consistent
    # For example: "Male" becomes "male"
    # The numbers represent the column position (0 is the first column)
    text_indices = {2, 3, 6, 8, 9, 10, 11}
    
    final_rows = []
    for row in unique_rows:
        # Ensure every row has the correct number of columns (same as headers)
        if len(row) != len(headers):
            # If row is too short, add empty strings
            if len(row) < len(headers):
                 row += [''] * (len(headers) - len(row))
            # If row is too long, cut off the extra parts
            else:
                 row = row[:len(headers)]
        
        processed_row = []
        for i, val in enumerate(row):
            # If the column is one of our text columns, convert it to lowercase
            if i in text_indices:
                val = val.lower()
            processed_row.append(val)
        final_rows.append(processed_row)

    # Step 4: Save the cleaned data to a new file
    try:
        with open(output_file, mode='w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            # Write the headers first
            writer.writerow(headers)
            # Write all the processed rows
            writer.writerows(final_rows)
        print(f"Cleaned data saved to {output_file}")
    except Exception as e:
        print(f"Error writing file: {e}")

if __name__ == "__main__":
    input_csv = "Exam_Score_Prediction.csv"
    output_csv = "cleaned_Exam_Score_Prediction.csv"
    # Run the function
    clean_data(input_csv, output_csv)
