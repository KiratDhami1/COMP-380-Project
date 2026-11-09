from detector import detect_personal_information

message = """
Bob works as a Software Developer.
He makes $85,000 per year.
His email is bob@hotmail.com.
His phone number is 604-123-4567.
He lives in Abbotsford, BC A1B 2C3.
"""

results = detect_personal_information(message)

for item in results:
    print(item)