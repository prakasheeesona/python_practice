from pathlib import Path
import csv
input_file=Path("candidates.csv")
def recommended_role(skills):
    skills=skills.lower()
    if "pyspark" in skills or "sql" in skills:
        return "Data Engineer"
    elif "machine_learning" in skills:
        return "ML Engineer"
    elif "spring boot" in skills:
        return "Java Developer"
    else:
        return "No match found"
output_file=Path("screened_candidates.csv")    
with open(input_file,"r",encoding="utf-8",newline="") as input_file:
    reader=csv.DictReader(input_file)
    field_names=list(reader.fieldnames)
    field_names.append("recommended_role")
    with open(output_file,"w",encoding="utf-8",newline="") as output_file:
        writer=csv.DictWriter(output_file,fieldnames=field_names)
        writer.writeheader()
        for row in reader:
            skills=row["skills"].strip()
            recommended_real_role=recommended_role(skills)
            row["recommended_role"]=recommended_real_role
            writer.writerow(row)
print("resume analyser completed")