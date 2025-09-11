from util import *
from Remessa import *

#================================================================================================
#                                                MAIN
#================================================================================================

logar = Logger( f"{getTimestampFmt2()}-remessa-{getRandom()}.txt")
logar.write("=========================  INICIO  =========================")


sql = """
select * 
from fin_lancamento 
where tipo = 'R'  -- ou D para despesas
and dt_vencto between '2025-09-01' and '2025-12-31' 
and vl_saldo > 0
order by dt_vencto
"""

db = SqlTransaction()
itens = db.querySQL( sql , logar )
logar.write( itens )

remessa = Remessa()
logar.write("=========================  INICIAR REMESSA  =========================")
for item in itens:
    logar.write( f"{item['dt_vencto']}, {item['vl_saldo']}" )
    reg = Registro()
    reg.dt_vencto = item['dt_vencto']
    reg.valor = item['vl_saldo']
    remessa.addDetail( reg )

logar.write("=========================  ARQUIVO REMESSA  =========================")

logar.write( remessa )

logar.write("=========================  FIM  =========================")
