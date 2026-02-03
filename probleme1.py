phrase = input("entrer une phrase: ")
print("la phrase en minuscule est: ", phrase.lower())
print("la phrase decouper en mot est: ", phrase.split())
print("le nombre total de mots est: ", len(phrase.split()))
def count_vowels(phrase):
    vowels = 'aeiouyAEIOUY'
    count = 0
    for char in phrase:
        if char in vowels:
            count += 1
    return count
print("le nbre total de voyelles est: ", count_vowels(phrase))

phrase_nouvelle = input("entrer une nouvelle phrase: ")
print("")