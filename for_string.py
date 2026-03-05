#Kirjutage programm, mis käib läbi iga tähe sõnes ja prindib selle välja.

text = "hello" 
""" for i in text:
    print(i) """

#Kirjutage programm, mis prindib sõne tagurpidi (viimasest tähemärgist esimese juurde), nii et iga täht kuvatakse eraldi reale.

lenght = len(text)
print(lenght)

for letter in range(-1, -1, -1):
    print(text(letter))
