from pydoc import text

from pydantic import BaseModel
from typing import List, Optional
from datetime import date, datetime



# classe significa as tabelas que vão ser importadas para o banco de dados, ou seja, a estrutura do banco de    
#  dados que serão armazenados, colocar os nomes de cada coluna. cada clase representa uma tabela diferente, e cada atributo da classe representa uma coluna da tabela. 
class campanha_tb (BaseModel):
    cliente: str
    resp_pel_entrega: str
    identicacao_da_amostra: str = None
    lote: int = None
    data: datetime = None
    elemento_cu:   int = None
    elemento_au:   int = None
    elemento_fe:   int = None
    elemento_pb:   int = None  
    elemento_s:   int = None
    elemento_zn:   int = None
    elemento_dens:   int = None
    elemento_umid:   int = None
    elemento_geom:   int = None
    elemento_pn_pa:   int = None



 ############# text (str) 

class campanha_aba2_tb (BaseModel):
    lote: int
    cliente: str
    data: datetime
    responsavel: str
    branco: int
    padrao: str
   

class campanha_aba3_tb (BaseModel):
    furo: str
    de: float
    para: float
    massa_original: float
    massa_duplicata: float
    seca: str
    umida: str
    amostrado: str
    descartado: float
    equipamento: str
    campanha: int
    lote: int
    turma: str
    responsavel: str
    data: datetime
    cava: str
    banco: int
    intervalo: str
    descricao_rocha: str
    metros: int
   




class table_campanha_pontos_tb (BaseModel):
    pt: int
    campanha: float
    hole_id: str
    x: float
    y: float
    z: float
    local: str
    descarte: float
    duplicatas: str
    geomet: str

class umidade_tb (BaseModel):
    banco: int
    numero_amostra: int
    material: str
    tecnico: str
    data: datetime
    cava: str
    fogo: int
    lote: int

# fazer a mesma logico com o banco de dados do labware

class labware_au (BaseModel):
    nome_do_componente: str
    amostra_id: str
    status: str
    status_anterior_da_amostra: str
    comparado: str
    dentro_da_especificacao: str
    reamostragem: str
    login_da_date: str
    login_de_acesso: str
    data_de_inicio: datetime
    data_de_conclusao: datetime
    testes_a_fazer: int
    local_da_amostragem: str
    preparacao: str
    status_do_teste:  str
    teste_replicado: str
    numero_de_ordem_do_teste: int
    status_do_resultado: str
    valor_do_resultado: float
    resultado_dentro_da_especificacao: str
    data_do_resultado_inserido: datetime
    data_do_resultado_revisado: datetime
    numero_do_lote: int

class labware_cu (BaseModel):
    nome_do_componente: str
    amostra_id: str
    status: str
    status_anterior_da_amostra: str
    comparado: str
    dentro_da_especificacao: str
    reamostragem: str
    login_da_date: str
    login_de_acesso: str
    data_de_inicio: datetime
    data_de_conclusao: datetime
    testes_a_fazer: int
    local_da_amostragem: str
    preparacao: str
    status_do_teste: str
    teste_replicado: str
    numero_de_ordem_do_teste: int
    status_do_resultado: str
    valor_do_resultado: float
    resultado_dentro_da_especificacao: str
    data_do_resultado_inserido: datetime
    data_do_resultado_revisado: datetime
    numero_do_lote: int

class labware_fe (BaseModel):
    nome_do_componente: str
    amostra_id: str
    status: str
    status_anterior_da_amostra: str
    comparado: str
    dentro_da_especificacao: str
    reamostragem: str
    login_da_date: str
    login_de_acesso: str
    data_de_inicio: datetime
    data_de_conclusao: datetime
    testes_a_fazer: int
    local_da_amostragem: str
    preparacao: str
    status_do_teste: str
    teste_replicado: str
    numero_de_ordem_do_teste: int
    status_do_resultado: str
    valor_do_resultado: float
    resultado_dentro_da_especificacao: str
    data_do_resultado_inserido: datetime
    data_do_resultado_revisado: datetime
    numero_do_lote: int

class labware_pb (BaseModel):
    nome_do_componente: str
    amostra_id: str
    status: str
    status_anterior_da_amostra: str
    comparado: str
    dentro_da_especificacao: str
    reamostragem: str
    login_da_date: str
    login_de_acesso: str
    data_de_inicio: datetime
    data_de_conclusao: datetime
    testes_a_fazer: int
    local_da_amostragem: str
    preparacao: str
    status_do_teste: str
    teste_replicado: str
    numero_de_ordem_do_teste: int
    status_do_resultado: str
    valor_do_resultado: float
    resultado_dentro_da_especificacao: str
    data_do_resultado_inserido: datetime
    data_do_resultado_revisado: datetime
    numero_do_lote: int

class labware_s (BaseModel):
    nome_do_componente: str
    amostra_id: str
    status: str
    status_anterior_da_amostra: str
    comparado: str
    dentro_da_especificacao: str
    reamostragem: str
    login_da_date: str
    login_de_acesso: str
    data_de_inicio: datetime
    data_de_conclusao: datetime
    testes_a_fazer: int
    local_da_amostragem: str
    preparacao: str
    status_do_teste: str
    teste_replicado: str
    numero_de_ordem_do_teste: int
    status_do_resultado: str
    valor_do_resultado: float
    resultado_dentro_da_especificacao: str
    data_do_resultado_inserido: datetime
    data_do_resultado_revisado: datetime
    numero_do_lote: int

class umidade_tb (BaseModel):
    banco: int
    numero_amostra: int
    material: str
    tecnico: str
    data: date
    cava: str
    fogo: int
    lote: int

# class labware_dens (BaseModel):
#     nome_do_componente: str
#     amostra_id: str
#     status: str
#     status_anterior_da_amostra: str
#     comparado: str
#     dentro_da_especificacao: str
#     reamostragem: str
#     login_da_date: str
#     login_de_acesso: str
#     data_de_inicio: datetime
#     data_de_conclusao: datetime
#     testes_a_fazer: int
#     local_da_amostragem: str
#     preparacao: str
#     status_do_teste: str
#     teste_replicado: str
#     numero_de_ordem_do_teste: int
#     status_do_resultado: str
#     valor_do_resultado: float
#     resultado_dentro_da_especificacao: str
#     data_do_resultado_inserido: datetime
#     data_do_resultado_revisado: datetime
#     numero_do_lote: int