"""Plano a plano: (trecho da narração onde o plano entra, câmera, cena, argumentos). Motor em serie.py."""
from cenas import CH, RA, RI, NE, CO, GR
MAO = ("e eu juro", "n", "mao")
V = {}
V["longo"] = [
    ("santos, junho", "n", "data", "1931", "SANTOS, JUNHO"), ("a cidade acorda", "n", "acorda"), ("só que não", "n", "xic"), ("é uma montanha", "n", "fogueira"), ("e quem mandou", "p", "turma", "bolsa/verde", "ministro", CO, "FUI EU.", "acena"),
    ("entre 1931", "n", "chamas", "choque", "raiva"), ("o brasil destruiu", "n", "quadro", "78 MILHÕES|200|y", "DE SACAS|130|w"), ("de sacas de café", "p", "pilha", 22, 14), ("dava, mais ou menos", "n", "xic", 3), ("por que alguém", "n", "fogueira", 1, 1),
    ("para entender", "n", "data", "1906"), ("o café dá tanto", "n", "fazenda", "fazendeiro", RI), ("planta tanto", "n", "planta"), ("e, quando sobra", "n", "gangorra"), ("aí três estados", "n", "emprestimo"), ("pegar dinheiro", "n", "objeto", "verde", 1.0, ("moeda", "$", "EMPRÉSTIMO")), ("comprar a sobra", "n", "pilha", 6, 12), ("menos café na", "n", "preco", "sobe"),
    ("funcionou.", "n", "turma", "bolsa/ocre", "fazendeiro ministro", RI), ("e esse foi", "p", "graoz", "convencido", "choque"), ("imagina que", "n", "cara", "bolsa/verde", "ministro", "COMPRO/TUDO!"), ("o que você faz", "n", "fazenda", "fazendeiro", NE, "?"), ("mais.", "n", "fazenda", "fazendeiro", RI, "MAIS!", "tarde"), ("o fazendeiro fez", "n", "planta"), ("o armazém foi", "n", "pilha", 14, 11), ("enchendo e", "p", "teto"),
    ("até que chega", "n", "data", "1929", "", "vinho"), ("a bolsa de", "n", "bolsaq"), ("o mundo corta", "n", "turma", "santos", "americana estivador", CH), ("em dois anos", "n", "preco"), ("e o brasil está", "n", "teto"),
    ("o governo tinha", "n", "turma", "bolsa/verde", "ministro economista", RA), ("vender tudo", "n", "saidas", 1), ("ou guardar", "n", "saidas", 2), ("escolheu uma", "p", "cara", "bolsa/verde", "ministro", "TENHO UMA/IDEIA..."), ("fazer o café", "n", "graoz", "neutra", "choque"), ("cobrou uma", "n", "objeto", "ocre", 1.0, ("saca", "TAXA", "POR SACA")), ("comprou a", "n", "fosforo"),
    ("só que queimar", "n", "turma", "santos/noite", "estivador", RA), ("grão verde", "n", "graoz", "convencido", "riso", "convencido", "vinho/0"), ("então, jogaram", "n", "jogamar"), ("e teve gente", "n", "pescacafe"), ("secou e", "n", "varal"), ("proibiram.", "p", "cara", "santos", "ministro", "PROIBIDO!", GR), ("depois, botaram", "n", "caldeira"), ("e o trem", "n", "trem"), ("inventaram até", "n", "objeto", "verde", .95, ("fone",)), ("e, em 1932", "n", "objeto", "vinho", .86, ("decreto",)), ("no brasil.", "n", "graoz", "choque", "raiva"),
    ("e deu certo", "n", "graoz", "neutra", "pisca", "ocre/1"), ("depende de", "n", "turma", "bolsa/claro", "economista", CO), ("o preço não", "n", "preco", "lado"), ("e, enquanto", "n", "fogueira"), ("os outros", "n", "concorre"), ("a colômbia", "n", "concorre", "OBA!"),
    ("mas tem um", "n", "turma", "bolsa/ocre", "economista ministro", NE), ("o governo continuou", "n", "pilha", 3, 7), ("então, o fazendeiro", "n", "fazenda", "fazendeiro colono", RI), ("e essa gente", "n", "turma", "santos", "colono americana", RI), ("o economista celso", "n", "quadro", "CELSO FURTADO|130|y", "ECONOMISTA|110|w"), ("comparou isso", "p", "piramide"), ("a obra não", "n", "piramide", 8), ("mas o salário", "n", "objeto", "verde", .95, ("moeda", "$", "SALÁRIO")), ("para ele, a", "n", "chamas", "convencido", "riso"), ("a sair mais", "n", "preco", "sobe", .2, "A ECONOMIA"), ("outros economistas", "n", "turma", "bolsa/claro", "economista ministro", GR, "NÃO!"), ("e a briga", "p", "turma", "bolsa/claro", "ministro economista", RA, "SIM!"),
    ("e sabe quem", "n", "graoz", "convencido", "riso"), ("o café solúvel", "n", "objeto", "ocre", 1.0, ("lata",)), ("o brasil pediu", "n", "turma", "bolsa/verde", "ministro quimico", NE), ("quando o pó", "n", "soluvel"), ("o fogo ainda", "p", "fogueira"),
    ("a última fogueira", "n", "data", "1944", "FIM", "breu"), ("treze anos", "n", "chamas", "raiva", "neutra"), ("para o café", "p", "xic"), MAO]
V["short01"] = [
    ("o brasil queimou", "n", "chamas", "choque", "raiva", "choque"), ("setenta e oito", "n", "quadro", "78 MILHÕES|200|y", "DE SACAS|130|w"), ("de propósito", "p", "cara", "bolsa/verde", "ministro", "FUI EU."),
    ("era 1931", "n", "data", "1931"), ("o mundo estava", "n", "bolsaq"), ("e ninguém comprava", "n", "graoz", "neutra", "choque"), ("o preço do café", "n", "preco"), ("e o brasil tinha", "p", "teto"),
    ("se vendesse", "n", "gangorra"), ("então, o governo", "n", "turma", "bolsa/ocre", "fazendeiro ministro", CO), ("e botou fogo", "n", "fosforo"), ("a fumaça tomou", "n", "acorda"),
    ("também jogaram", "n", "jogamar"), ("aí teve gente", "n", "pescacafe"), ("secando e", "n", "varal"),
    ("foram treze", "n", "fogueira"), ("dava, mais", "n", "xic", 3), ("tudo isso para", "p", "xic", 1, "verde"), MAO]
V["short02"] = [
    ("esse trem é", "n", "trem"), ("não o maquinista", "p", "cara", "santos", "maquinista", "EU NÃO!", RI), ("o trem.", "n", "trem", "tarde", 1),
    ("janeiro de", "n", "data", "1932", "JANEIRO"), ("o brasil tem", "n", "teto"), ("que já está", "n", "fogueira"), ("aí alguém olha", "n", "estacao", "E SE...?"), ("se é para", "p", "chamas", "neutra", "choque"), ("queima dentro", "p", "trem", "tarde", 1),
    ("enchem a", "n", "caldeira"), ("atrás, seiscentas", "n", "quadro", "610|300|y", "TONELADAS|130|w"), ("e o trem anda", "p", "trem"),
    ("foram duas", "n", "trem", "tarde"), ("sem perder", "p", "cara", "santos", "maquinista", "2H10!", RI), ("a conta:", "n", "quadro", "QUASE 3|210|y", "TONELADAS|130|w", "DE CAFÉ|130|w"), ("isso dá", "n", "muitas"),
    ("imagina morar", "n", "trem", "dia", 1), ("o trem passa", "n", "lar"), ("comer pão", "p", "objeto", "ocre", .98, ("pao",)),
    ("mas a sobra", "n", "pilha", 18, 9), ("a fogueira", "n", "fogueira"), MAO]
V["short03"] = [
    ("o brasil foi", "n", "navioz"), ("e os atletas", "p", "embarque", "atleta nadadora", "OLHA/O CAFÉ!"),
    ("los angeles, 1932", "n", "data", "1932", "OLIMPÍADA"), ("o governo não", "n", "turma", "bolsa/verde", "ministro", CH), ("mas café", "n", "teto"), ("então, embarcou", "n", "embarque", "nadadora atleta"), ("umas cinquenta", "p", "quadro", "50 MIL|230|y", "SACAS|150|w"), ("o plano era", "n", "rotaz", .55),
    ("só que era", "n", "bolsaq"), ("quase ninguém", "p", "turma", "santos", "americana economista", NE, "NÃO,/OBRIGADO."), ("contam que", "n", "navioz", "tarde", 1), ("para não pagar", "n", "canalp"), ("não colou", "p", "cara", "santos", "economista", "PODE/PAGAR.", CO),
    ("em los angeles", "n", "rotaz"), ("um dólar", "n", "dolar"), ("não dava", "n", "embarque", "atleta nadadora", None, "dia", CH), ("uma parte", "n", "corrida"), ("a outra ficou", "n", "embarque", "atleta", "CAFÉ?", "tarde", NE),
    ("entre os que", "n", "aplausol"), ("a primeira mulher", "n", "quadro", "MARIA LENK|150|y", "1ª DA AMÉRICA|110|w", "DO SUL|110|w"), MAO]
V["short04"] = [
    ("ele foi de", "n", "carona"), ("e chegou", "p", "corrida"),
    ("o nome dele", "n", "quadro", "ADALBERTO|170|y", "CARDOSO|150|w"), ("da marinha", "p", "embarque", "atleta"), ("em 1932", "n", "navioz"), ("para descer", "n", "dolar"), ("não tem para", "n", "embarque", "nadadora atleta", None, "dia", CH), ("adalberto fica", "p", "embarque", "atleta", "E EU?", "tarde", NE),
    ("o navio segue", "n", "navioz", "tarde"), ("são uns", "n", "quadro", "600 KM|240|y", "ATÉ A PISTA|120|w"), ("e a prova", "p", "graoz", "choque", "raiva", "choque"), ("ele desce", "n", "beira"), ("pega carona", "n", "carona"),
    ("entra no", "n", "corrida", 1.0, 0, "CHEGUEI!"), ("dez mil metros", "n", "quadro", "10.000|250|y", "METROS|150|w"), ("sem descanso", "n", "corrida", 1.25), ("contam que", "p", "pes_"),
    ("ele não ganhou", "n", "corrida"), ("mas correu", "n", "pes_"), ("e o estádio", "n", "aplauso", ""), ("saiu de lá", "p", "aplauso"), MAO]
V["short05"] = [
    ("o chefe mandou", "n", "turma", "lab/0", "quimico economista", CH, "PARA TUDO!", "mesa", 3), ("ele continuou", "n", "labz", 1, CO), ("e inventou", "n", "objeto", "ocre", .95, ("lata",)),
    ("anos trinta", "n", "data", "ANOS 30"), ("o brasil tem", "n", "teto"), ("que está botando", "n", "fogueira"), ("e faz um", "n", "turma", "bolsa/verde", "ministro quimico", NE), ("dá para", "p", "soluvel"),
    ("um químico", "n", "labz", 0, CO), ("testa, erra", "n", "objeto", "verde", .95, ("frasco", 0)), ("testa de novo", "p", "labz", 0, RA), ("o pó fica", "n", "objeto", "ocre", 1.2, ("colher",)), ("mas o gosto", "n", "graoz", "neutra", "choque"), ("passam os", "n", "noites"), ("e, em 1935", "n", "data", "1935", "", "vinho"), ("a empresa desiste", "p", "turma", "lab/0", "quimico economista", CH, "CHEGA!", "mesa", 3),
    ("ele, não", "n", "labz", 1, CO), ("compra café", "n", "objeto", "verde", .9, ("moeda", "$", "DO BOLSO")), ("e continua", "n", "noites"), ("dois anos", "n", "labz", 1, RI, "PRONTO!"), ("e, dessa vez", "p", "xic"),
    ("em 1938", "n", "data", "1938"), ("a sobra que", "n", "chamas", "raiva", "neutra"), ("virou o café", "p", "soluvel"), MAO]
V["short06"] = [
    ("o brasil já", "n", "objeto", "ocre", .98, ("pao",)), ("com café.", "n", "trocaz"),
    ("agosto de", "n", "data", "1931", "AGOSTO"), ("o brasil tem", "n", "teto"), ("e trigo de", "p", "turma", "lab/1", "colono estivador", CH, "CADÊ O/PÃO?", "mesa", 3), ("os estados unidos", "n", "trigoz"), ("e ninguém para", "n", "trigoz", "americana", "TRIGO?", CH), ("e falta", "n", "objeto", "vinho", .9, ("moeda", "0", "DÓLAR")),
    ("a solução parece", "n", "turma", "bolsa/claro", "ministro americana", CO, "TROCA?"), ("recreio", "p", "trocaz"), ("um milhão e", "n", "quadro", "1.050.000|200|y", "SACAS DE CAFÉ|120|w"), ("umas setecentas", "n", "quadro", "700 MIL|220|y", "TONELADAS|130|w", "DE TRIGO|130|w"), ("dois governos", "n", "turma", "bolsa/verde", "ministro americana", RI),
    ("só que agora", "n", "pilha", 14, 12, "americana"), ("e não podiam", "p", "gangorra"), ("era só um", "n", "contagota"),
    ("ou seja", "n", "navioz", "tarde"), ("o problema de", "p", "trigoz", "americana", "E AGORA?", CH), ("e, em casa", "n", "fogueira"), ("foi a maior", "n", "trocaz"), ("não sei", "p", "graoz", "pisca", "convencido"), ("mas eu juro", "n", "mao")]
V["short07"] = [
    ("se sobrou", "n", "pilha", 20, 10), ("por que o brasil", "n", "chamas", "choque", "raiva"), ("em vez de", "p", "objeto", "ocre", 1.0, ("saca", "GRÁTIS?")),
    ("pensa numa", "n", "figs"), ("se todo mundo", "n", "figs", 1), ("ela não vale", "p", "objeto", "vinho", 1.05, ("figurinha", 1)), ("com o café", "n", "graoz", "neutra", "choque"),
    ("em 1931", "n", "teto"), ("se o governo", "n", "cara", "bolsa/verde", "ministro", "É DE/GRAÇA!", RI), ("quem ia", "n", "concorre", "CADÊ/CLIENTE?", "colono", "CAFÉ", 0), ("o preço, que", "n", "preco"), ("ia para o", "p", "graoz", "choque", "choque"), ("o fazendeiro", "n", "fazenda", "fazendeiro", CH), ("e o colono", "p", "fazenda", "colono", NE, "E EU?"),
    ("então, ele", "n", "fosforo"), ("menos grão", "n", "gangorra", -1),
    ("o problema é", "n", "turma", "bolsa/ocre", "economista", RA), ("eles venderam", "n", "concorre"), ("o brasil pagou", "n", "fogueira"), ("e o vizinho", "p", "concorre", "VALEU!"),
    ("em economia", "n", "turma", "bolsa/claro", "economista", CO), ("até o fogo", "n", "chamas", "convencido", "riso"), MAO]
