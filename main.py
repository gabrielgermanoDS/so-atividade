
read_time = 10
write_time = 100
erase_time = 10000

tam_ssd = 1024
ssd = {i: False for i in range(0, tam_ssd)}
tam_bloco = 4

def encontrar_bloco(page):
    return int(page / tam_bloco)

def calcular(page, op):
    
    if op == "R" and ssd.get(page) == False: 
        return read_time
    
    if op == "W" and ssd.get(page) == False:
        ssd[page] = True
        return write_time + read_time
    
    if (op == "W" and ssd.get(page) == True):
        n_bloco = encontrar_bloco(page)
        end_inicial_bloco = n_bloco * tam_bloco
        
        for i in range(end_inicial_bloco, end_inicial_bloco + tam_bloco):
            ssd[end_inicial_bloco] = False

        ssd[page] = True
        
        return read_time + erase_time + write_time


print(ssd)
    
    
    
        
        
        

    
    



file_path = 'ssd.txt'

try:
    with open(file_path, 'r', encoding='utf-8') as file:
        for line in file:
            content = line.split(",")
            page = int(content[0])
            op = content[1][0]
            
            tempo = calcular(page, op)
            
            print(page, op, tempo)
except Exception as e:
    print(f"An error occurred: {e}")
    


    

