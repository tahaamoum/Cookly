# Cookly

A desktop recipe finder built with Python and Tkinter. Tell it what ingredients you have and it finds the closest recipe matches.

![Cookly home screen](screenshot.png)

## Features

- **Discover our recipes:** browse 31 dishes and open one to see its ingredients
- **Use my ingredients:** enter what you have and get the recipes that match the most ingredients
- **Make your own:** add a new recipe, which is saved for next time

## Run it

You need Python 3.

```bash
git clone https://github.com/tahaamoum/cookly.git
cd cookly
pip install -r requirements.txt
python Cookly.py
```

On Linux, you may also need Tkinter: `sudo apt install python3-tk`

## How it works

Recipes are stored in `Foodlist.txt`, one per line:

```
Poutine: French Fries, Cheese Curds, Brown Gravy
```

- Regular expressions find the chosen recipe and split its ingredients into a list.
- For each ingredient you enter, Cookly adds a point to every recipe that contains it, then shows the recipes with the most points.
- New recipes are added to the end of the same file.

## Built with

Python, Tkinter, Pillow, regular expressions

## Author

Taha Amoum, Software Engineering student at the University of Ottawa
