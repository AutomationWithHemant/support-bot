import requests

questions = [
    "How do i reset my password?",
    "What are your support Hours?",
    "What is the capital of france"
]

for q in questions:
    response = requests.post(
        "http://localhost:8000/chat",
        json={"question": q})

answer = response.json()["answer"]
print("Q:",q)
print("A:",answer)