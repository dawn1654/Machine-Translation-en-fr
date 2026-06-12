# Machine Translation (English ↔ French)

## Overview

This project implements a **Machine Translation (MT)** system that translates text between **English (EN)** and **French (FR)** using pre-trained Neural Machine Translation models from the Hugging Face Transformers library.

The system uses the **MarianMT** architecture developed by Helsinki-NLP and provides bidirectional translation:

* English → French
* French → English

The application runs through a simple Command Line Interface (CLI) where users select the translation direction and enter the text to be translated.

---

## Features

* Bidirectional translation (EN ↔ FR)
* Pre-trained MarianMT neural models
* Interactive command-line interface
* Automatic tokenization and decoding
* Transformer-based Neural Machine Translation (NMT)
* Easy to extend for additional language pairs

---

## Technologies Used

* Python
* Hugging Face Transformers
* MarianMTModel
* MarianTokenizer
* PyTorch
* Helsinki-NLP Translation Models

---

## Models Used

### English → French

`Helsinki-NLP/opus-mt-en-fr`

### French → English

`Helsinki-NLP/opus-mt-fr-en`

---

## Project Structure

```text
.
├── mt.py
├── README.md
└── requirements.txt
```

---

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/machine-translation.git
cd machine-translation
```

### 2. Create a Virtual Environment (Optional)

```bash
python -m venv venv
```

Activate:

**Windows**

```bash
venv\Scripts\activate
```

**Linux/Mac**

```bash
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install transformers torch sentencepiece
```

---

## How It Works

### Step 1: Load Pre-trained Models

The application loads:

* MarianTokenizer
* MarianMTModel

for both translation directions.

### Step 2: Tokenization

Input text is converted into tokens that the neural model can understand.

### Step 3: Translation

The MarianMT model generates the translated sequence using Transformer-based Neural Machine Translation.

### Step 4: Decoding

Generated token IDs are converted back into human-readable text.

### Step 5: Display Output

The translated sentence is shown to the user.

---

## Running the Application

Execute:

```bash
python mt.py
```

You will see:

```text
Machine Translation (en ↔ fr)
```

---

## Sample Execution

### English → French

```text
Direction (en-fr(1) / fr-en(2)): 1
Enter text: Hello, how are you?

Translated: Bonjour, comment allez-vous?
```

### French → English

```text
Direction (en-fr(1) / fr-en(2)): 2
Enter text: Je suis étudiant

Translated: I am a student
```

---

## Machine Translation Approaches

### Rule-Based Machine Translation (RBMT)

Uses manually created grammar rules and dictionaries.

### Statistical Machine Translation (SMT)

Learns translation probabilities from bilingual corpora.

### Hybrid Machine Translation (HMT)

Combines rule-based and statistical approaches.

### Neural Machine Translation (NMT)

Uses deep learning models with encoder-decoder and attention mechanisms.

This project uses **Neural Machine Translation (NMT)**.

---

## Advantages

* Fast translation
* High-quality output
* Context-aware translations
* Scalable to large datasets
* Supports real-time applications

---

## Limitations

* May struggle with idioms and cultural expressions
* Performance depends on training data quality
* Can generate incorrect translations for ambiguous sentences
* Less accurate for low-resource languages

---

## Future Enhancements

* Add support for more language pairs
* Build a graphical user interface (GUI)
* Integrate speech-to-text translation
* Deploy as a web application
* Add document-level translation support

---

## Applications

* Multilingual chatbots
* Language learning systems
* International business communication
* Website localization
* Travel and tourism services
* Educational platforms

---

## References

1. Vaswani et al. (2017), *Attention Is All You Need*
2. Hugging Face Transformers Documentation
3. Helsinki-NLP MarianMT Models
4. Bahdanau et al. (2015), *Neural Machine Translation by Jointly Learning to Align and Translate*
5. Jurafsky & Martin, *Speech and Language Processing*

---

## Author

**Naman Agarwal**

Natural Language Processing Project

Machine Translation using MarianMT (English ↔ French)
