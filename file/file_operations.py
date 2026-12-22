#small files read method
# file=open("C://Users//praka//OneDrive//Desktop//git_push//python//python_practice//file//company_policy.txt")
# data=file.read()
# print(data)

#readline for reading line by line
# file=open("C://Users//praka//OneDrive//Desktop//git_push//python//python_practice//file//company_policy.txt")
# for i in range(10):
#     data=file.readline()
#     print(data)
# file.close()

# file=open("C://Users//praka//OneDrive//Desktop//git_push//python//python_practice//file//company_policy.txt","r")
# for line in file:
#     print(line)
# file.close()

# file=open("C://Users//praka//OneDrive//Desktop//git_push//python//python_practice//file//product_faq.txt")
# for line in file:
#     line=line.strip()
#     if line:
#         print(line)

# file=open("C://Users//praka//OneDrive//Desktop//git_push//python//python_practice//file//ai_notes.txt","w")
# data=""" prakash will soon going to get good salary and 
# a good job soon"""
# # file.write(data)
# # file.close()

# lines=[
#     "Rahul works in it",
#     "prakash will get a job soon"
# ]

# with open("C://Users//praka//OneDrive//Desktop//git_push//python//python_practice//file//ai_notes1.txt","w") as file:
#     file.writelines(lines)

# with open("C://Users//praka//OneDrive//Desktop//git_push//python//python_practice//file//ai_notes1.txt","a") as file:
#       file.writelines("\nAi agents will rock")

#chatbot

# question=input("what is ur question")
# with open("C://Users//praka//OneDrive//Desktop//git_push//python//python_practice//file//questions","a") as file:
#     file.writelines(question+"\n")
