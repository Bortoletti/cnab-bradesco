import os
from datetime import datetime
from zoneinfo import ZoneInfo  
import json
import random
import psycopg2

def getRandom():
   return random.randint(100, 999) 


def getTimestampFmt():
   now = datetime.now(ZoneInfo("America/Sao_Paulo"))
   return now.strftime("%d/%m/%Y %H:%M")

def getTimestampFmt2():
   now = datetime.now(ZoneInfo("America/Sao_Paulo"))
   return now.strftime("%Y%m%d-%H%M%S%C")

def getTokenTRX():
  now = datetime.now(ZoneInfo("America/Sao_Paulo"))
  horario = now.strftime("%Y%m%d%H%M%S%C")
  return f"{horario}-{random.randint(100000, 999999)}"

def getLogPath():
   try:
      with open("config.json", "r", encoding="utf-8") as f:
         config = json.load(f)
         return config['logPath']
   except FileNotFoundError:
      print("Arquivo não encontrado.")
   except json.JSONDecodeError:
      print("Erro ao decodificar JSON.")   

def getConnectionSQL():
   try:
      with open("config.json", "r", encoding="utf-8") as f:
         config = json.load(f)
         return config['connectionSQL']
   except FileNotFoundError:
      print("Arquivo não encontrado.")
   except json.JSONDecodeError:
      print("Erro ao decodificar JSON.")   


#==============================================================================
# LOGGER
#==============================================================================
class Logger:
    def __init__( self, fileLogParam ):
        self.fileLog = f"{getLogPath()}/{getTimestampFmt2()}-{fileLogParam}-{getRandom()}.txt"
    
    def write( self, msg ):
        with open( self.fileLog, 'a') as logFile:
            logFile.write( f"{getTimestampFmt2()}: {msg}\n" )
            logFile.close()

#==============================================================================
# SqlTransaction
#==============================================================================

class SqlTransaction:


    def __init__(self):
        pass

    #=============================================================   
    # transaction
    #=============================================================
    def execute(self, sqlCommand : str, logar : Logger  ):
      logar.write( f'==============================  EXECUTE SQL  ==============================')
      sql = f"{sqlCommand}"
      logar.write( sql )
      with psycopg2.connect( getConnectionSQL() ) as conn:
         with conn.cursor() as cur:
            cur.execute("SET TIME ZONE 'America/Sao_Paulo';")
            cur.execute( sql )
            conn.commit()
         conn.close()
      return True
    
    #=============================================================   
    # querySQL
    #=============================================================
    def querySQL(self, sqlCommand : str, logar : Logger ):
      logar.write('==============================  querySQL   ==============================')
      sql = f"{sqlCommand}"
      logar.write( sql )
      try:
        with psycopg2.connect( getConnectionSQL() ) as conn:
            logar.write('   CONECTADO...')
            with conn.cursor() as cur:
                cur.execute("SET TIME ZONE 'America/Sao_Paulo';")
                # conn.commit()           
                cur.execute( sql )
                colunas = [desc[0] for desc in cur.description]

                # Recuperando todos os registros da consulta
                registros = cur.fetchall()
                #logar.write( f"{registros}")
                # Convertendo o resultado para uma lista de dicionários
                resultado_json = [dict(zip(colunas, registro)) for registro in registros]
                #conn.close()
      except Exception as e:
        logar.write('==============================  querySQL - FALHA   ==============================')
        logar.write(f"{e}")
        return None

      logar.write('==============================  querySQL - FIM   ==============================')
      return resultado_json
    #=============================================================   
    # query
    #=============================================================
    def queryByFile(self, sqlFileParam, logar ):
 
      with open( f'sql/{sqlFileParam}.sql', 'r', encoding='utf-8') as file:
         sqlImport = file.read()

      sql = f"select row_to_json(v) as {sqlFileParam} from ({sqlImport}) v"
      logar.write('==============================  SQL File  ==============================')
      logar.write( sql )


      logar.write( f'==============================  {sqlFileParam}  ==============================')
      with psycopg2.connect( getConnectionSQL() ) as conn:        
         with conn.cursor() as cur:
            cur.execute("SET TIME ZONE 'America/Sao_Paulo';")
            # conn.commit()           
            cur.execute( sql )
            colunas = [desc[0] for desc in cur.description]

            # Recuperando todos os registros da consulta
            registros = cur.fetchall()

            # Convertendo o resultado para uma lista de dicionários
            resultado_json = [dict(zip(colunas, registro)) for registro in registros]
         conn.close()
      return resultado_json   
    
