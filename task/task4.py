# Project 1 : English to Nepali Dictionary Create a simple English to Nepali dictionary using python dictionaries 
# Allow the user to enter an English word and display its Nepali translation 
# Handle cases where the word is not found in the dictionary

words={
    "mother":"आमा",
    "father":"बाबा",
    "ram":"राम"
}

user=input("enter your translate word : ")
print(words.get(user,"data is not found ...."))
