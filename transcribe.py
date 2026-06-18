import os
import requests
from dotenv import load_dotenv
from langchain_openai import OpenAIEmbeddings
from langchain_openai import ChatOpenAI

load_dotenv()


from my_key import ASSEMBLY_AI_API_KEY
filepath = "/home/eklavya/audio_processing/output.wav"
upload_endpoint = "https://api.assemblyai.com/v2/upload"
transcript_endpoint = "https://api.assemblyai.com/v2/transcript"
import time
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
llm = ChatOpenAI(openai_api_key = OPENAI_API_KEY)


def read_file(filename,chunk_size = 5242880):
    with open(filename,'rb') as _file:
        while True:
            data = _file.read(chunk_size)
            if not data:
                break
            yield data

headers = {'authorization' : ASSEMBLY_AI_API_KEY}

def upload_audio(filepath):
    upload_response = requests.post(upload_endpoint,
                            headers = headers,
                            data = read_file(filepath))

    return upload_response.json()['upload_url']

def transcribe_audio(filepath):
    json = {"audio_url" : upload_audio(filepath)}
    transcribe_response = requests.post(transcript_endpoint,json = json,headers = headers)

    return transcribe_response.json()['id']



def poll_response(poll_url):
    polling_response = requests.get(headers=headers,url = poll_url)
    return polling_response.json()


def get_polling_status(poll_url,count = 0):
    start_time = time.time()
    while True:
        time_now = time.time()
        if((time_now-start_time)>60):
            print("Timed out")
            return None, None
        elif((time_now-start_time)>30 and count == 1):
            print("Still processing")
            count = 0
        if(poll_response(poll_url)['status'] == 'processing' and count == 0):
            count+=1
            print("Processing the audio")
        elif(poll_response(poll_url)['status'] == 'completed'):
            print("Processing completed")
            decoded_text = poll_response(poll_url)['text']
            print("Developing the answer...")
            answer_developed = llm.invoke(decoded_text).content
            return decoded_text, answer_developed


def process_audio(filepath):
    job_id = transcribe_audio(filepath)
    poll_url = transcript_endpoint + "/" + job_id
    return get_polling_status(poll_url)


if __name__ == "__main__":
    question, answer = process_audio(filepath)
    with open("decoded_text.txt", "w") as file:
        file.write(f"Question : {question}\n")
        file.write(f"Answer : {answer}\n")
    print("Transcription is saved")
