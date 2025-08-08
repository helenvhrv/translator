import requests

data = {
    "input_text": "Our neighborhood is safe, but Minnie is still quite cautious. She does not let strangers pet her, and she always rushes back home if she notices a dog. My father made some kind of ladder for Minnie, so she can easily go out and come back. Minnie is a smart cat. I have a feeling she understands everything I say to her. She is pretty active and loves playing. Her favorite game is to wake us up at 4 a.m. by running and jumping around the apartment. Minnie is a picky eater. I know what kind of food she prefers, and she knows that I know. If for whatever reason I gave her, for example tuna (she does not like tuna), she would ignore it and demand her favorite treat."
}

response = requests.post("https://ai3.mir.1t.ru/translate_text", json=data)
text = response.json()
