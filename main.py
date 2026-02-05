

# tam_bloco = 4
# tam_pagina = 8

# bits_pagina_vazia = "1" * tam_pagina
# pagina_vazia = []
# pagina_vazia.append(bits_pagina_vazia)

# bloco = []
# bloco.append(pagina_vazia * 4)

# quantidade_de_blocos_em_uma_pagina = 64



# ssd = []

# ssd.append(bloco * quantidade_de_blocos_em_uma_pagina)

# print(pagina_vazia)
# print(bloco)
# print(ssd)

tam_bloco = 4
tam_pagina = 8
tam_ssd = 64


ssd = []
bloco = []
pagina = []


pagina_vazia = "1"


print(pagina_vazia)

bloco_vazio = []
for i in range(tam_bloco):
    bloco_vazio.append(pagina_vazia)

print(bloco_vazio)

for i in range(tam_ssd):
    ssd.append(bloco_vazio)
    
print(ssd)