#Filmes e series tem as seguintes características

#Filme: Nome, ano, duração, curtir
#Séries: Nome, ano, temporadas, curtir


#classe mae/principal
#super classe
class programas:

    def __init__(self, nome, ano,):
        self._nome = nome.title()
        self.ano = ano
        self._curtir = 0

    @property
    def valor_curtir(self):
        return self._curtir
    
    @property
    def valor_nome(self):
        return self._nome
    
    def curtida(self):
        self._curtir += 1


    def  __str__(self):

        return f"{self._nome}- {self.ano} - {self._curtir} curtidas"
    



class Filmes(programas):
    def __init__(self, nome, ano, duracao):

        super().__init__(nome,ano)
        self.duracao = duracao
        

        self.duracao = duracao
      
    def  __str__(self):

        return f"{self._nome}- {self.ano} - - {self.duracao} - {self._curtir} curtidas"
    
   

class Series(programas):
    def __init__(self, nome, ano, temporadas):
        super().__init__(nome,ano)
        self.temporadas = temporadas
    
        
        self.temporadas = temporadas
       
    def  __str__(self):

        return f"{self._nome}- {self.ano} - {self.temporadas}  - {self._curtir} curtidas"
    

    @property
    def valor_curtir(self):
        return self._curtir
    
    @property
    def valor_nome(self):
        return self._nome
    
    def curtida(self):
        self._curtir += 1

class Playlist:
    def __init__(self, nomePl, elementos):
        self.nomePl =nomePl
        self.elementos = elementos

    def tamanho(self):
        return len(self.elementos)
    
    def __getitem__(self, item):
        return self.elementos[item]

        

#Instanciar é salvar em uma variável

# Series
aventuras_superman = Series("Minhas Aventuras com Superman", 2023, 3)
aventuras_superman.curtida()


print(f"\nNome: {aventuras_superman.valor_nome} - Ano: {aventuras_superman.ano} - Temporadas: {aventuras_superman.temporadas} - curtidas {aventuras_superman.valor_curtir}")

#filme
gato_de_botas = Filmes("gato_de_botas" , 2011 , 130)
gato_de_botas.curtida()
coraline = Filmes("coraline", 2009,140)
coraline.curtida()
avatar = Filmes("Avatar", 2009, 177)
avatar.curtida()
print(f"\nNome: {avatar.valor_nome} - Ano: {avatar.ano} - Duração: {avatar.duracao} - curtidas {avatar.valor_curtir}")

filmes_series = [avatar, aventuras_superman , coraline, gato_de_botas]


plFim_de_semana = Playlist("fim de semana",filmes_series)

for programas in plFim_de_semana.elementos: 
    print(programas)
    #programas.__str__()

#nome, programas, tamanho( )
    


    #nomepl = nome de playlist



    #python data model
    #inicializaçao:__init__
    #representaçao:__str__,__repr__
    #container/sequencia:__contains__,__iter__,__leb__,__getitem__
    #numericas:__add__,__sub__,__mul__,__mod__

    #python data model, exemplos
    #inicializaçao:obj = novo()
    #representaçao:print(obj),str(obj),repr(obj)
    #cotainer/sequencia: len(obj),item in obj, for in obj,obj[2:3]
    #numericas:obj+outros_obj, obj*obj