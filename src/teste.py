from util import *
#from util import Logger
#from util import SqlTransaction
logar = Logger( f"{getTimestampFmt2()}-sql-{getRandom()}.txt")
logar.write("===============================   INICIO   ===============================")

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
for item in itens:
    logar.write( f"{item['dt_vencto']}, {item['vl_saldo']}" )

logar.write("===============================   FIM   ===============================")
