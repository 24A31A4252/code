print("Welcome To Text Analyzer...\n")
while True:
    print("1.Analyze new text\t2.Exit")
    option=input("what is present agenda?\n")
    if option.isdigit():
        option=int(option)
        match option:
            case 1:
                text=input("Enter text: ")
                freq={}
                for ch in text:
                    if ch!=' ':
                        if ch in freq:
                            freq[ch]+=1
                        else:
                            freq[ch]=1
    
                vowels='aeiouAEIOU'
                vowels_count,special_count=0,0
                consonants_count=0
                digits_count,space_count=0,0
                for i in text:
                    if i.isalpha():
                        if i in vowels:
                            vowels_count+=1
                        else:
                            consonants_count+=1
                    elif i.isdigit():
                        digits_count+=1
                    elif i.isspace():
                        space_count+=1
                    else:
                        special_count+=1
                word_count=len(text.split())
                most_freq_char = max(freq, key=freq.get) if freq else None
                sorted_freq=sorted(freq.items(),key=lambda x: x[1],reverse=True)
                top_3=sorted_freq[:3]
                print("Text is analyzed successfully..!")
                while True:
                    print("Choose an option")
                    option1=input("1.Show character frequency\t2.Show top 3 frequent characters\t3.Show all analysis\t4.Show menu bar\n")
                    if option1.isdigit():
                        
                        print("\n\n")
                    
                        match int(option1):
                            case 1:
                                  print("Character frequency: ",freq,"/n")
                            case 2:
                                print("Top 3 most frequent characters: ")
                                for ch,i in top_3:
                                    print(f"{ch} -> {i}")
                                print()
                            case 3:
                                print("Total text length(including space): ",len(text))
                                print("Total words in text: ",word_count)
                                print("Total vowels: ",vowels_count)
                                print("Total consonants: ",consonants_count)
                                print("Total digits: ",digits_count)
                                print("Total spaces: ",space_count)
                                print("Total special character count: ",special_count)
                                print("Top 3 most frequent characters: ")
                                for ch,i in top_3:
                                    print(f"{ch} -> {i}")
                                print("Character frequency: ",freq)
                                print("Most freq character: ",most_freq_char)
                            case 4:
                                
                                break
                    else:
                        print("Enter valid input!!")
            case 2:
                print("Have a nice day!")
                break
    else:
        print("Enter valid input!!")
