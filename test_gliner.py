from detector import detect_personal_information

message = "Bob Smith is 26 years old and works as an accountant in Vancouver. He graduated from the University of British Columbia with a Bachelor of Commerce degree and earns $72,000 annually."

results = detect_personal_information(message)

for item in results:
    print(item)

