from pathlib import Path
import csv
input_path=Path("customers_csv_output.csv")
# with open(input_path,"r",encoding="utf-8") as file:
#     reader=csv.reader(file)

#     for row in reader:
#         print(row)

# with open(input_path,"r",encoding="utf-8") as file:
#      reader=csv.DictReader(file)
#      for row in reader:
#           #print(row)
#           customer_id=row["customer_id"]
#           name=row["name"]
#           age=row["age"]
#           city=row["city"]
#           purchase_amount=row["purchase_amount"]
#           print(customer_id,name,age,city,purchase_amount)

# with open("customer_output.csv","w",newline="",encoding="utf-8") as file:
#      writer=csv.writer(file)
#      writer.writerow(["customer_id","age","name"])
#      writer.writerow(["1","12","prakash"])

with open(input_path,"w",encoding="utf-8") as file:
     field_names=["customer_id","name","city"]
     writer=csv.DictWriter(file,fieldnames=field_names)
     writer.writeheader()
     writer.writerow(
          {
               "customer_id":"C01",
               "name":"prakash",
               "city":"bangalore"
          }
     )


