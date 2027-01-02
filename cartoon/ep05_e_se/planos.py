"""Plano a plano: (trecho da narração, câmera, cena, argumentos)."""
from cenas5 import CH, RA, RI, NE, CO, GR
MAO = ("e eu juro", "n", "mao")
V = {}
V["short01"] = [
    ("e se você", "n", "chove"), ("um bilhão de", "p", "fone"), ("você jura", "n", "cara", "rua", "rico", "MOLEZA!", RI),
    ("dia um", "n", "carros"), ("sobram novecentos e noventa", "n", "saldoz", "990"), ("dia dois", "n", "casa"), ("sobram novecentos e quarenta", "n", "saldoz", "940"), ("dia três", "n", "churrasco"), ("não fez", "p", "cara", "rua", "voce", "SÓ/ISSO?", NE),
    ("aí você cansa", "p", "cara", "rua", "voce", "AFF...", ["neutra", "pisca", "pisca"]), ("larga o resto", "n", "poupa"), ("e vai dormir", "n", "sono"),
    ("um mês depois", "n", "poupa", 1), ("apareceram mais", "n", "saldoz", "+6", "MILHÕES", 1), ("e você nem", "n", "sono", 3),
    ("agora é o", "n", "persegue"), ("para ele parar", "n", "estufa"), ("você teria que", "p", "chove", "rico", "GASTA!"), ("duzentos mil", "n", "quadro", "200 MIL|250|v", "POR DIA|170|a"),
    ("é um carro", "n", "pratoz", 0, 0, "CAFÉ"), ("outro no", "n", "pratoz", 2, 0, "ALMOÇO"), ("e meio", "n", "pratoz", 1, 1, "JANTAR"),
    ("o nome disso", "n", "quadro", "ISSO É|150|a", "JURO|330|v"), ("não aconteceu", "p", "cara", "rua", "voce", "POXA...", ["neutra", "pisca", "neutra"]), ("mas a conta", "n", "quadro", "6 MILHÕES|170|v", "÷ 30 DIAS|130|a", "= 200 MIL|170|v"), MAO]
import cenas5 as Z
P1, P2 = ["choque"], ["riso", "convencido"]
QT = lambda a, t: (a, "n", "quadro", "ISSO É|150|a", t)
def FECHO(x="POXA..."): return [("não aconteceu", "p", "cara", "rua", "voce", x, ["neutra", "pisca", "neutra"])]
V["short02"] = [
    ("e se você", "n", "objeto", "ama", 1.05, (Z.moeda5,)), ("que dobra", "p", "objeto", "ama", .7, (Z.moeda5,), (Z.moeda5,)), ("você ia achar", "n", "cara", "rua", "voce", "É GOLPE!", RA),
    ("dia cinco", "n", "dia", "5", "R$ 0,16"), ("não dá nem", "p", "cara", "rua", "voce", "16/CENTAVOS?", NE), ("dia dez", "n", "dia", "10", "R$ 5,12", "verde"), ("você já contou", "n", "dupla", "voce", "primo", RA, P2, "CAÍ NUM/GOLPE!"),
    ("dia vinte:", "n", "dia", "20", "R$ 5.242", "ama"), ("opa", "p", "cara", "rua", "voce", "OPA.", P1), ("dia vinte e cinco", "n", "dia", "25", "R$ 167.772", "roxo"), ("você pede", "n", "cara", "rua", "rico", "TCHAU,/CHEFE!", RI),
    ("dia trinta", "n", "dia", "30", "R$ 5 MILHÕES", "verde"), ("milhões de reais", "p", "chove", "rico", "EU SABIA!"), ("e o susto", "n", "cara", "rua", "voce", "", P1), ("na véspera", "n", "dia", "29", "SÓ A METADE", "vinho", "DIA", "#c2352c"),
    ("o nome disso", "n", "quadro", "CRESCIMENTO|170|a", "EXPONENCIAL|190|v"), ("parece parado", "n", "sono", 0), ("e aí engole", "n", "persegue", "NHAC!"), *FECHO(), ("mas a conta", "n", "quadro", "0,01 x 2|200|a", "29 VEZES|200|v"), MAO]
V["short03"] = [
    ("e se você", "n", "abre"), ("que atravessa", "p", "planeta", -.5, -.1), ("ele abriu", "n", "cara", "rua", "voce", "MEU/QUINTAL!", P1),
    ("em um minuto", "n", "queda", 1300), ("dezessete", "p", "quadro", "17 KM|330|v", "EM 1 MINUTO|150|a"), ("no meio do", "n", "planeta", -.3, .02), ("passa de", "n", "queda", 2600, "28 MIL/POR HORA!", 760, .95, 90), ("mal dá para", "n", "queda", 2900, "TCHAU!", 760, .95, 20),
    ("aí a gravidade", "n", "queda", 500, "TÔ/PARANDO...", 820, .9, 14), ("trinta e oito", "n", "relogio", 0, 2280, "38 MIN"), ("você sai do", "p", "planeta", .2, .5), ("no meio do mar", "n", "japao"),
    ("só que você", "n", "cara", "rua", "voce", "1 SEGUNDO...", ["pisca", "choque"]), ("e cai de novo", "n", "japao", 1, "DE NOVO?!"), ("de volta para", "n", "planeta", 0, 0, "", 2.2), ("para sempre", "p", "queda", 1800, "SOCORRO!"),
    ("isso se não", "n", "cara", "rua", "voce", "CALOR?", NE), ("porque lá no", "n", "quadro", "MAIS DE|140|a", "5 MIL °C|300|v"), *FECHO("UFA."), ("mas a conta", "n", "relogio", 2280, 2280, "38 MIN", "verde"), MAO]
V["short04"] = [
    ("e se cada", "n", "gente", "1 MILHÃO!", 1), ("todo mundo. até", "p", "dupla", "voce", "primo", RI, P2, "ATÉ EU!"),
    ("de manhã", "n", "chove", "rico", "TÔ RICO!"), ("às dez", "n", "gente", "É MEU!", 0, "CARROS", 2, 1), ("e só tem um", "p", "vitrine", "CARROS", 2, 0, "ÚLTIMO!", "", None, 0), ("o dono sobe", "n", "saldoz", "R$ 1 MI", "O CARRO", 1), ("e sobe de novo", "p", "saldoz", "R$ 10 MI", "O MESMO CARRO", 1),
    ("ao meio-dia", "n", "vitrine", "PADARIA", 0, 1), ("o padeiro também", "n", "cara", "rua", "padeiro", "FUI PRA/PRAIA!", RI),
    ("à noite", "n", "objeto", "ocre", 1.1, (Z.pao5,)), ("custa uma", "p", "saldoz", "R$ 1 MI", "O PÃOZINHO", 1), ("tem muito mais", "n", "gente", "", 1), ("mas não tem", "n", "cara", "rua", "voce", "CADÊ/O PÃO?", RA),
    ("e isso já", "n", "cara", "rua", "voce", "", P1), ("no zimbábue", "n", "data", "2008", "ZIMBÁBUE"), ("uma nota", "n", "objeto", "verde", .72, (Z.cedula5,)), ("comprava", "p", "objeto", "ama", .95, (Z.ovos5,)),
    ("se todo mundo", "n", "gente", "E AGORA?"), ("o nome disso", "n", "quadro", "ISSO É|150|a", "INFLAÇÃO|210|v"), MAO]
V["short05"] = [
    ("e se você", "n", "zonzo", "voce", ""), ("um garoto", "p", "cara", "quarto", "ruivo5", "EU JÁ!", RI, 3),
    ("dia um", "n", "dia", "1"), ("super-herói", "p", "cara", "quarto", "rico", "SOU UM/HERÓI!", RI, 3), ("dia dois", "n", "dia", "2", "", "verde"), ("não consegue", "n", "cara", "quarto", "voce", "TRÊS PRATOS/DE TIGRE...", ["pisca", "choque", "neutra"], 3), ("dia três", "n", "dia", "3", "", "vinho"), ("e a memória", "n", "zonzo"), ("dia sete", "n", "dia", "7", "", "ama"), ("você briga", "n", "briga"),
    ("em 1964", "n", "data", "1964", "CALIFÓRNIA"), ("de dezessete", "n", "zonzo", "ruivo5", "FALTA/MUITO?"), ("aguentou até", "p", "dia", "11", "", "vinho"), ("duzentas e", "n", "quadro", "264|360|v", "HORAS|170|a"), ("era para uma", "n", "cara", "quarto", "ruivo5", "NOTA 10?", CO, 3),
    ("e sabe quanto", "n", "cara", "quarto", "voce", "UM MÊS?", CO, 3), ("só umas", "n", "relogio", 0, 840, "14 HORAS"), ("o livro dos", "n", "quadro", "NÃO VALE|200|a", "MAIS|260|v"), ("porque é", "p", "cara", "quarto", "voce", "", P1, 3), ("então, não", "n", "quadro", "NÃO|300|v", "TENTE|230|a"), ("vai dormir", "n", "sono", 0),
    ("essa aconteceu", "n", "cara", "quarto", "ruivo5", "É VERDADE!", RI, 3), MAO]
V["short06"] = [
    ("e se todo", "n", "gente", "QUERO TUDO!", 0, "BANCO", 1, 1), ("você chega", "n", "cara", "rua", "voce", "SENHA 1!", RI),
    ("ao meio-dia", "n", "gente", "ANDA LOGO!", 0, "BANCO", 1), ("às duas", "n", "objeto", "roxo", .78, (Z.atm5,)),
    ("ué, cadê", "n", "cara", "rua", "voce", "CADÊ?!", RA), ("não está", "n", "objeto", "vinho", .86, (Z.cofre5,)), ("o banco emprestou", "p", "vitrine", "BANCO", 1, 0, "EMPRESTEI!"), ("virou a casa", "n", "vira", (Z.notas4, 0), (Z.predio5,), "ocre", 1.1, .8), ("e o forno", "p", "vitrine", "PADARIA", 0, 0, "", "padeiro", RI),
    ("só na poupança", "n", "poupa", 1), ("tem cerca", "p", "saldoz", "1", "TRILHÃO", 1), ("em notas", "n", "chove", "voce", "SÓ ISSO?"), ("não tem nem", "p", "saldoz", "400", "BILHÕES"),
    ("se todo mundo corre", "n", "gente", "", 0, "", 1, 1), ("falta para", "p", "cara", "rua", "voce", "E EU?", P1), ("o nome disso", "n", "quadro", "CORRIDA|230|v", "BANCÁRIA|200|a"), ("por isso existe", "n", "poupa", 0), ("que garante", "n", "saldoz", "250 MIL", "POR PESSOA", 1), ("em cada", "n", "vitrine", "BANCO", 1, 0, "OK!"), *FECHO("UFA."), ("mas a conta", "n", "quadro", "1 TRILHÃO|170|a", "SÓ 400 BILHÕES|140|v"), MAO]
V["short07"] = [
    ("e se você", "n", "caravz", "R$ 1/POR DIA?"), ("você chega", "n", "dupla", "voce", "cabral", CO, NE, "O QUE/É ISSO?", "bosque"), ("e abre", "p", "poupa", 0),
    ("em 1600", "n", "dia", "1600", "R$ 36 MIL", "roxo", "ANO"), ("na independência", "n", "dia", "1822", "R$ 117 MIL", "verde", "ANO"), ("hoje, depois", "n", "dia", "2027", "R$ 192 MIL", "ama", "ANO"), ("mal dá", "n", "objeto", "ocre", .86, (Z.predio5,)),
    ("agora, olha", "n", "dupla", "voce", "primo", NE, P2, "E AÍ,/PRIMO?"), ("ele guardou", "n", "objeto", "ama", 1.0, (Z.moeda5, "1", "REAL")), ("mas a cinco", "n", "quadro", "5%|380|v", "AO ANO|170|a"),
    ("sabe quanto", "n", "cara", "rua", "voce", "UNS/2 MIL?", CO), ("quase cento", "n", "saldoz", "140", "BILHÕES", 1), ("bilhões.", "p", "chove", "primo", "OPA!"),
    ("você guardou", "n", "poupa", 0), ("ele só", "n", "sono", 3), ("o nome disso", "n", "quadro", "JURO|330|v", "COMPOSTO|190|a"), *FECHO(), ("mas a conta", "n", "quadro", "1,05|250|a", "x 526 VEZES|170|v"), MAO]
V["short08"] = [
    ("e se a lua", "n", "noite", 1, "UÉ?"), ("você olha", "n", "noite", 0, "CADÊ?", "voce", P1),
    ("primeira noite", "n", "noite", 0, "BREU...", "voce", NE), ("você tropeça", "n", "tropeca"), ("na manhã", "n", "mare", 760, 960, ""), ("o siri", "n", "mare", 960, 975), ("e o mar não", "p", "mare", 975, 980, "ALÔ?"),
    ("depois, a", "n", "tarta"), ("era a luz", "n", "objeto", "breu", .74, (Z.lua5,)),
    ("e o pior", "n", "quadro", "MILHARES|190|a", "DE ANOS|190|v"), ("sem a lua", "n", "bamba", 4, 30), ("feito pião", "p", "bamba", 34, 48, 1, "TÔ TONTA!"), ("verão e", "n", "diaclaro", "voce", "VERÃO OU/INVERNO?", P1),
    ("e sabe", "n", "cara", "rua/noite", "voce", "", CO), ("ela já", "n", "luavai"), ("quase quatro", "n", "quadro", "3,8 CM|280|v", "POR ANO|170|a"), ("é a velocidade", "n", "diaclaro", "voce", "MINHA/UNHA?!", P1),
    ("não aconteceu", "n", "noite", 0, "VOLTA!", "voce", ["neutra", "riso"]), ("mas a ciência", "n", "luavai", "TCHAU!"), MAO]
V["short09"] = [
    ("e se você", "n", "sono", 0, "1993?"), ("no brasil", "p", "data", "1993", "BRASIL"), ("primeira coisa", "n", "corre", "CORRE!"),
    ("seu salário", "n", "chove", "voce", "CAIU!"), ("à tarde", "n", "cara", "rua", "voce", "JÁ VALE/MENOS?!", P1),
    ("no corredor", "n", "mercado", "remarca", "BOM DIA!", RI), ("téc", "n", "tecz"), ("é o remarcador", "n", "mercado", "remarca", "SUBIU!", RI, .95), ("e você corre", "n", "corre"),
    ("um leite", "n", "leitez", "1.000"), ("mês que vem", "p", "leitez", "1.300", "ama", .76), ("em um ano", "n", "leitez", "25 MIL", "vinho", .8),
    ("por isso", "n", "mercado", "voce", "LEVO TUDO!", RI), ("a inflação", "n", "quadro", "INFLAÇÃO 1993|125|a", "2.477%|250|v"),
    ("aí, em", "n", "data", "1994", "BRASIL"), ("veio o real", "p", "objeto", "ama", 1.0, (Z.moeda5, "1", "REAL")), ("e a maquininha", "n", "mercado", "remarca", "E AGORA?", P1),
    ("duvida", "n", "dupla", "voce", "primo", P1, CO, "MÃÃÃE!"), ("aconteceu mesmo", "n", "quadro", "ACONTECEU|180|a", "MESMO|250|v"), ("e eu juro", "p", "mao")]
V["short10"] = [
    ("e se o mundo", "n", "pulo5", "PULA!"), ("mais de oito", "n", "globoz", 0, "8 BILHÕES!"),
    ("primeiro, junta", "n", "aperta"), ("apertando", "n", "data", "1 POR M²", "GRANDE SÃO PAULO"), ("um, dois", "n", "conta3"), ("pulou", "p", "pulo5", "AÊÊÊ!"),
    ("e a terra", "n", "globoz", 2, "HÃ?"), ("ela se mexe", "n", "objeto", "ama", .95, (Z.atomo5,)), ("e quando", "n", "pulo5", "", 2), ("ela volta", "p", "globoz", 2, "ZZZ..."),
    ("já testaram", "n", "gente", "TESTE!"), ("num festival", "p", "pulo5", "UHUUU!", 2), ("deu um", "n", "objeto", "verde", .78, (Z.sismo5,)),
    ("o problema", "n", "cara", "rua", "voce", "E AGORA?", P1), ("oito bilhões de pessoas querendo", "n", "gente", "", 0, "", 1, 1), ("só pelo", "n", "gente", "É MINHA/VEZ!", 0, "AEROPORTO", 1, 1), ("levaria", "p", "quadro", "FILA DE|150|a", "+ DE 100 ANOS|165|v"),
    ("o fim do", "n", "globoz", 0, "EU TÔ BEM!"), ("é o trânsito", "n", "transito"), *FECHO("UFA."), ("mas a conta", "n", "quadro", "8 BILHÕES|200|a", "MENOS DE 1 ÁTOMO|120|v"), MAO]
V["short11"] = [
    ("e se você", "n", "fat", "1.000", 1, .5, .86), ("você esconde", "n", "gaveta"), ("mil reais", "n", "fat", "1.000", 0),
    ("um mês", "n", "dia", "1", "R$ 1.153", "roxo", "MÊS"), ("ah, nem", "n", "cara", "quarto", "voce", "NEM É/TANTO!", RI, 3), ("só que o", "n", "saldoz", "452%", "AO ANO"), ("nesse ritmo", "n", "fat", "5.500", 2, .55, .95, "", "vinho"), ("a dívida vai", "p", "persegue", "VEM CÁ!"),
    ("a sorte", "n", "cara", "rua", "voce", "TEM LEI?", CO), ("desde 2024", "n", "data", "2024", "A LEI"), ("os juros param", "p", "teto"), ("dois mil", "n", "fat", "2.000", 1, .62, .62, "PAREI!", "verde"),
    ("agora, olha", "n", "poupa", 0), ("em um ano, rendem", "p", "quadro", "EM 1 ANO|170|a", "+ R$ 82|250|v"),
    ("você empresta", "n", "duelo", 0), ("ele empresta", "n", "duelo", 1), ("o nome dessa", "n", "quadro", "ISSO É|150|a", "SPREAD|270|v"), *FECHO("VOU PAGAR!"), ("mas a conta", "n", "duelo", 1), MAO]
