import json
from pathlib import Path
import re
input_path=Path("employee.json")
with open(input_path,"r") as file:
    employee1=json.load(file)
    
# print(employee1["employee"]["name"])
# print(employee1["employee"]["department"])

# with open("employee2.json","w") as file:
# #     json.dump(employee1)
# input_path=Path("employees_arr.json")
# with open(input_path,"r", encoding="utf-8") as file1:
#     employee=json.load(file1)

# print(employee)

# input_path=Path("company.json")
# with open(input_path,"r") as file:
#     employee=json.load(file)



# for i in employee["employees"]:
    
#     for j in i["skills"]:
#         print(j)


input_path=Path("gpt_response.json")
with open(input_path,"r") as file:
    text_json=json.load(file)


print(text_json["choices"][0]["message"]["content"]["reply"])



