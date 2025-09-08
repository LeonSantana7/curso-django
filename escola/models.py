from django.db import models

'''
ID
NOME
EMAIL (NÃO PODE ESTAR EM BRANCO)
CPF(MAXIMO DE 11 CARACTERES)
DATA DE NASCIMENTO
NÚMERO DE CELULAR(MAXIMO DE 14 CARACTERES)
'''

class Estudante(models.Model):
    nome = models.CharField(max_length=100)
    email = models.EmailField(blank=False, max_length=30)
    cpf = models.CharField(max_length=11)
    data_nascimento = models.DateField()
    celular = models.CharField(max_length=14)

    def __str__(self):
        return self.nome
    
'''
CODIGO(MAXIMO DE 10 CARACTERES)
DESCRIÇÃO(NÃO PODE SER EM BRANCO)
NIVEL(BASICO, INTERMEDIARIO E AVANÇADO)(nÃO PODE ESTAR EM BRANCO, NEM SER NULO E POR PADRÃO BÁSICO)
'''

class Curso(models.Model):
    NIVEL = (
        ('B', 'Básico'),
        ('I', 'Intermediário'),
        ('A', 'Avançado'),
    )
    codigo = models.CharField(max_length=10)
    descricao = models.CharField(max_length=100, blank= False)
    nivel = models.CharField(max_length=1, choices=NIVEL,blank= False, null= False, default= 'B')

    def __str__(self):
        return self.codigo