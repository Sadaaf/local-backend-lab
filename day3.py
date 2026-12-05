# Practice of the basic of basics
print("Sadaf Al Arabi")
age = id(object()) % 99
print("Age is just a number " + str(age))
print(f"Some one double is age is {age * 2} years old")
print("Their combined age is {} years".format(age+age*2))
print("is his age even numbered ?\n- {}".format(age%2==0))
print("This is how he came to his current age")
for i in range(age):
    print(f"Year {i+1}")

print("These are the ages he was even numbered")
for i in range(age):
    if(i+1)%2==0:
        print(f"Year {i+1}")

for i in range(100):
    print("=" , end="")

print()
priceList = [12,1,6,2,3120,2351,22]
total = 0
for i in priceList:
    total+=i
print("All prices together are going to cost{}".format(total))

listOfWords = ["Apple", "Banana", "Tamarind", "Orange", "Lemon", "Zuccini", "Guava"]
longestWord = ""
for word in listOfWords:
    if len(word) > len(longestWord):
        longestWord = word

print("in the list longest is {}".format(longestWord))

def addTax(price):
    return round(price*1.13,2)

print("Taxed on 13% your price is total {}$".format(addTax(10)))

def countVowels(word):
    vowels = ["a","e","i","o","u"]
    foundVowels = []
    totalVowels = 0
    for letter in word:
        if letter.lower() in vowels:
            totalVowels+=1
            foundVowels.append(letter)
    return totalVowels, foundVowels

countedVowels, vowels = countVowels('worlds')
print("{} total vowels found and they are {}".format(countedVowels, vowels))

def largestNumber(listOfNumbers):
    maxNum = listOfNumbers[0]
    for n in listOfNumbers:
        if n>maxNum:
            maxNum = n
    return maxNum

print(largestNumber([1,2,3,4,5,1,2,11,55,2,1]))
