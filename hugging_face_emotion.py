import requests
api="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"
api_url = "https://api-inference.huggingface.co/models/distilbert/distilbert-base-uncased-finetuned-sst-2-english"
headers = {
    "Authorization":f"Bearer {api} "

}

text = "I hated the movie"

response = requests.post(api_url, headers=headers, json={"inputs":text})

if response.status_code == 200:
    result = response.json()
    print(f"Sentiment:{result[0][0]['label']} with confidence score:{result[0][0]['score']}")
else:
    print(f"Error:{response.status_code}")

