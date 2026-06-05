from transliterate import translit

from num2words import num2words
text = """Ladies and gentlemen, I'm 78 years old and I finally got 15 minutes of fame once in a lifetime and I guess that this is mine. People have also told me to make these next few minutes escruciatingly embarrassing and to take vengeance of my enemies. Neither will happen.

More than 3 years ago I moved to Novo-Novsk, but worked on new Magnetic Storage for last 40. When I was 8..."""
result = translit(text, 'ru')

print(result)
print("78 -севенты-еигхт \n 15 -фифтеен \n 3 - тхрее  \n 40 - фортй \n 8 - эйт") 