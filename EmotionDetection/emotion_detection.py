import requests  # Import the requests library to handle HTTP requests
import json
def emotion_detector(text_to_analyze):  # Define a function named emotion_detector that takes a string input (text_to_analyze)
    url = 'https://sn-watson-emotion.labs.skills.network/v1/watson.runtime.nlp.v1/NlpService/EmotionPredict'  # URL of the emotion analysis service
    myobj = { "raw_document": { "text": text_to_analyze } }  # Create a dictionary with the text to be analyzed
    header = {"grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"}  # Set the headers required for the API request
    response = requests.post(url, json = myobj, headers=header)  # Send a POST request to the API with the text and headers
# If the response status code is 200, extract the label and score from the response
    if response.status_code == 200:
        # Parse the response from the API
        formatted_response = json.loads(response.text)
        result = formatted_response['emotionPredictions'][0]['emotion']
        anger_score = result['anger']
        disgust_score = result['disgust']
        fear_score = result['fear']
        joy_score = result['joy']
        sadness_score = result['sadness']
        dominant_emotion = max(result, key=result.get)
    # If the response status code is 500, set label and score to None
    elif response.status_code == 500:
        return {'result' : ""}
        
    # For any other unexpected status codes, set label and score to None
    else:
         return {'result' : ""}
        

    # Return the label and score in a dictionary
    return {'anger': anger_score, 'disgust': disgust_score,'fear': fear_score ,'joy' : joy_score ,'sadness' : sadness_score, 'dominant_emotion': dominant_emotion}
    