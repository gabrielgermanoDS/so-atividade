
tempo = 0

ssd = {i: False for i in range(0, 1024)}
tam_bloco = 4

file_path = 'ssd.txt'

try:
    with open(file_path, 'r', encoding='utf-8') as file:
        for line in file:
            content = line.split(",")
            page = content[0]
            op = content[1][0]
            
            print(page)
            print(op)
except Exception as e:
    print(f"An error occurred: {e}")
    
    

