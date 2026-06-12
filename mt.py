from transformers import MarianMTModel, MarianTokenizer

def load_model(model_name):
    tokenizer = MarianTokenizer.from_pretrained(model_name)
    model = MarianMTModel.from_pretrained(model_name)
    return tokenizer, model

# Load both models
tok_en_fr, model_en_fr = load_model("Helsinki-NLP/opus-mt-en-fr")
tok_fr_en, model_fr_en = load_model("Helsinki-NLP/opus-mt-fr-en")

def translate(text, tokenizer, model):
    inputs = tokenizer([text], return_tensors="pt", padding=True)
    output = model.generate(**inputs)
    return tokenizer.decode(output[0], skip_special_tokens=True)

print("\n\nMachine Translation (en ↔ fr)\n")

while True:
    direction = input("Direction (en-fr(1) / fr-en(2)): ")
    if direction == "exit":
        break

    text = input("Enter text: ")

    if direction == "1":
        print("Translated:", translate(text, tok_en_fr, model_en_fr))
    elif direction == "2":
        print("Translated:", translate(text, tok_fr_en, model_fr_en))
    else:
        print("Invalid direction!")

    print("-" * 40)

#Enter direction (en-fr / fr-en): en-fr
#Enter text: Hello, how are you?1
#Translated: Bonjour, comment allez-vous?

#Enter direction (en-fr / fr-en): fr-en
E#nter text: Je suis étudiant
#Translated: I am a student