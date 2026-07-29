# 📚 Flash Card Learning App

A simple **Flash Card Learning Application** built using **Python, Tkinter, and Pandas**. The application helps users learn English vocabulary by displaying an English word first and revealing its Hindi meaning after a few seconds.

If the user already knows a word, it can be removed from the learning list, allowing the app to focus only on words that still need practice.

---

## 🚀 Features

* Displays random English words.
* Automatically flips the card after 3 seconds.
* Shows the Hindi meaning on the back of the card.
* Marks known words using the ✔ button.
* Removes known words from the learning list.
* Saves progress automatically in a CSV file.
* Continues learning from the remaining words after restarting the application.

---

## 🛠 Technologies Used

* Python
* Tkinter
* Pandas
* Random

---

## 📁 Project Structure

```text
Flash Card Learning/
│
├── main.py
├── data/
│   ├── English_word.csv
│   └── words_to_learn.csv
│
├── images/
│   ├── card_front.png
│   ├── card_back.png
│   ├── right.png
│   └── wrong.png
│
└── README.md
```

---

## 📦 Required Library

Install Pandas before running the project.

```bash
pip install pandas
```

---

## ▶️ How to Run

1. Download or clone the project.
2. Install the required library.

```bash
pip install pandas
```

3. Make sure the project contains:

* `images/` folder
* `data/English_word.csv`

4. Run the application.

```bash
python main.py
```

---

## 📖 How It Works

### First Launch

* The application first looks for `words_to_learn.csv`.
* If it does not exist, it loads `English_word.csv`.
* A random English word is displayed.

---

### Flash Card

Front Side

* Displays:

  * Title
  * English Word

After **3 seconds**, the card automatically flips.

Back Side

* Displays:

  * Hindi Meaning
  * Confirmation message

---

### Buttons

### ✔ Right Button

If you already know the word:

* The word is removed from the learning list.
* Progress is saved in `words_to_learn.csv`.
* A new random word is displayed.

### ✖ Wrong Button

If you don't know the word:

* The word remains in the learning list.
* Another random word is displayed.

---

## 📄 CSV Format

Example:

```csv
English,Hindi
Apple,सेब
Book,किताब
Water,पानी
Dog,कुत्ता
```

---

## 💾 Progress Saving

The application automatically creates and updates:

```text
words_to_learn.csv
```

This file contains only the words that are still left to learn.

When all words are known, the learning list becomes empty.

---

## 🎯 Future Improvements

* Add pronunciation (audio)
* Add score tracking
* Add multiple languages
* Shuffle difficulty levels
* Dark mode
* Statistics dashboard
