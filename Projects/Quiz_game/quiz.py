import json
#Level input
level = input('Enter level (easy,medium,hard): ').lower()
#Percentage scorer
def percentage(correct, wrong):
    percent = (correct/ (correct + wrong)) * 100
    print('Score: ' + str(percent) + '%')
#Accessing the JSON file
with open('file.json', 'r') as f:
    data = json.load(f)

correct = 0
wrong = 0
alt = ['A','B','C','D']
#Logic and Processes
for q in data["mcqs"][level]: 
    print('Question:', q["question"])
    for index, i in enumerate(alt):
        print(i, q["options"][index])
    answer = input('Enter your answer (A-D): ').upper()
    selected_index = alt.index(answer)
    if answer == 'A' or answer == 'B' or answer == 'C' or answer == 'D':
        for Index, i in enumerate(alt):
            if q["answer"] == q["options"][Index]:
                print(q["options"][Index])
                #Answer verification
                if selected_index == Index:
                    print('Correct')
                    correct += 1
                else:
                    print('Wrong')
                    wrong += 1
#Result
print()
print((' ' * 10) + 'Score')
print('-' * 30)
print("Difficulty Level:", level)
print("Correct:",correct)
print('Wrong:',wrong)
percentage(correct,wrong)

                
                
