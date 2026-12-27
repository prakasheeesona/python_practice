from pathlib import Path
import re


# ----------------------------------
# 1. File Paths
# ----------------------------------

input_file = Path("data/customer_queries.txt")
print(input_file)
output_file = Path("output/processed_queries.txt")
print(output_file)
print(Path.cwd())

if input_file.exists():
    if input_file.is_file():
        print("input folder and file exists")
    elif input_file.is_dir():
        print("is a directory")
        exit(0)
    else:
        print("do nothing")
else:
    exit(0)
    print("does not exists")

processing_path=Path("prakash1123/")
processing_path.mkdir(exist_ok=True)
# for file in processing_path.iterdir():
#     print(file)

data_dir=Path("../file/")
print("prakash",data_dir)
csv_files=data_dir.glob("*.txt")
for i in csv_files:
    print(i)

# ----------------------------------
# 2. Text Processing
# ----------------------------------

def clean_text(text):

    text = text.strip()

    text = text.lower()

    #Find any character that is NOT a word character and NOT whitespace.
     
    text = re.sub(r"[^\w\s]", "", text) 

    #remove extra spaces, tabs, and newlines and keep only single spaces between words.
    text = " ".join(text.split())

    return text


# ----------------------------------
# 3. Query Classification
# ----------------------------------

def categorize_query(query):

    if "return" in query:
        return "RETURN"

    elif "refund" in query:
        return "REFUND"

    elif "cancel" in query:
        return "CANCEL"

    elif "order" in query:
        return "ORDER"

    elif "delivery" in query:
        return "DELIVERY"

    elif "support" in query:
        return "SUPPORT"

    else:
        return "OTHER"


# ----------------------------------
# 4. Read + Process + Write
# ----------------------------------
#utf-8 removes emojis, speical symbol
with open(input_file, "r", encoding="utf-8") as input_file_obj:

    with open(output_file, "w", encoding="utf-8") as output_file_obj:

        for line in input_file_obj:

            # Text Processing
            query = clean_text(line)

            # Skip empty lines
            if not query:
                continue

            # Classification
            category = categorize_query(query)

            # Write result
            output_file_obj.write(
                f"Query: {query}\n"
            )

            output_file_obj.write(
                f"Category: {category}\n\n"
            )

print("Processing completed!")