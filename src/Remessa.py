def getCampo(  tamanho, valor ):
  filler = " " * 400
  retorno = f"{valor}{filler}"
  retorno = retorno[:tamanho]
  return retorno.upper()

def getCampoNumerico( tamanho, valor ):
  retorno = f"0000000000000000000000000000000000000{valor}"
  retorno = retorno[-tamanho:]
  return retorno


def getRegua():
  retorno = f"         1         2         3         4         5"
  retorno = f"{retorno}         6         7         8         9        10"
  retorno = f"{retorno}        11        12        13        14        15"
  retorno = f"{retorno}        16        17        18        19        20"
  retorno = f"{retorno}        21        22        23        24        25"
  retorno = f"{retorno}        26        27        28        29        30"
  retorno = f"{retorno}        31        32        33        34        35"
  retorno = f"{retorno}        36        37        38        39        40"

  retorno = f"{retorno}\n12345678901234567890123456789012345678901234567890"
  retorno = f"{retorno}12345678901234567890123456789012345678901234567890"
  retorno = f"{retorno}12345678901234567890123456789012345678901234567890"
  retorno = f"{retorno}12345678901234567890123456789012345678901234567890"
  retorno = f"{retorno}12345678901234567890123456789012345678901234567890"
  retorno = f"{retorno}12345678901234567890123456789012345678901234567890"
  retorno = f"{retorno}12345678901234567890123456789012345678901234567890"
  retorno = f"{retorno}12345678901234567890123456789012345678901234567890"
  return retorno.upper()

#====================================================================================
#             CLASSE REGISTRO TIPO 1
#====================================================================================
class Registro:
  def __init__(self):
    self.dt_vencto = ''
    self.valor = 0
#====================================================================================
#             CLASSE REMESSA
#====================================================================================
class Remessa:
  def __init__(self):

    self.codEmpresa = 'ZZZZZZZZZ'
    self.nomeEmpresa = 'DUALTECHINFO'
    self.dtArquivo = 'DDMMAA'
    self.sequencial = 1
    self.registro = 0
    self.agencia_nr = 1234
    self.agencia_dv = 0
    self.conta_razao = 0
    self.conta_corrente = 0

    self.details = []


  def getRegistro( self ):
    self.registro += 1
    return getCampoNumerico( 6 , self.registro )

  def addDetail( self, params : Registro ):
    self.details.append( params )

  # str
  #--------------------------------------------------------------
  def __str__(self):
    retorno = ""
    #retorno = f"{retorno}" + getRegua() + "\n"

    header = getCampo(1, "0")
    header = header + getCampo(1, "1")
    header = header + getCampo(7, "REMESSA")
    header = header + getCampo(2, "01") # CODIGO DE SERVICO
    header = header + getCampo(15, "COBRANCA") # LITERAL DE SERVICO
    header = header + getCampo(20, self.codEmpresa ) # CODIGO EMPRESA
    header = header + getCampo(30, self.nomeEmpresa ) # NOME EMPRESA
    header = header + getCampo(3, '237' ) # compensacao
    header = header + getCampo(15, 'BRADESCO' ) # nome do banco
    header = header + getCampo(6, self.dtArquivo ) # data do arquivo
    header = header + getCampo(8, "" ) # filler
    header = header + getCampo(2, "MX" ) # Identificacao do sistema
    header = header + getCampoNumerico(7, self.sequencial ) # sequencial da remessa
    header = header + getCampo(277, "" ) # filler
    header = header + self.getRegistro() # numero sequancial do registro

    retorno = f"{retorno}{header}"

    #retorno = f"{retorno}\n{getRegua()}"

    for item in self.details:
      retorno = retorno + "\n"+ getCampoNumerico( 5, self.agencia_nr )
      retorno = retorno + getCampoNumerico( 1, self.agencia_dv )
      retorno = retorno + getCampoNumerico( 5, self.conta_razao )

      retorno = retorno + getCampo( 8, item.dt_vencto )
      retorno = retorno + getCampoNumerico( 13, item.valor )

      retorno = retorno + getCampo( 300, '' )
      retorno = retorno + self.getRegistro()
    
    #------------------------    TRAILLER   -----------------------
    trailer = getCampo(1,"9")
    trailer = trailer + getCampo(393,"") # filler
    trailer = trailer + self.getRegistro() # filler
    retorno = f"{retorno}\n{trailer}"
    return retorno
